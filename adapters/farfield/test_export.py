"""Read back the generated RDF by ear, mechanism and frequency, including duplicates."""
import contextlib
import io
import tempfile
import unittest
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace

from rdflib import Graph, Namespace, RDFS

from export_sstim import describe, export, main

S = Namespace("https://w3id.org/sstim#")
EX = Namespace("https://w3id.org/sstim/exposure#")
V = Namespace("https://w3id.org/sstim/vocab#")
LEFT, RIGHT, BOTH = EX.placementEarLeft, EX.placementEarRight, EX.placementEars
DIRECT = V.mechanismDirectPresentation
AM = V.mechanismAmplitudeModulation
BEAT = V.mechanismBinauralBeat
BASE = "https://example.org/plan/a/"
EXAMPLE = Path(__file__).with_name("example.yaml")


def rows(turtle):
    graph = Graph().parse(data=turtle, format="turtle")
    for channel in graph.objects(None, S.hasStimulusChannel):
        rendering = graph.value(channel, S.hasSignalRendering)
        signal = graph.value(rendering, S.rendersSignal)
        carrier = graph.value(rendering, S.renderingCarrierHz)
        yield (
            graph.value(channel, EX.hasBodyPlacement),
            graph.value(rendering, S.hasRenderingMechanism),
            float(graph.value(signal, S.hzMin)), float(graph.value(signal, S.hzMax)),
            float(carrier) if carrier is not None else None,
        )


def mapped(**settings):
    from farfield.session import load_session_dict

    group = {"name": "tone", **settings}
    if "pairs" not in group and "sam" not in group:
        group["pairs"] = [{"mono": 300.0}]
    session = load_session_dict({
        "name": "demo", "title": "Demo", "fidelity": "original", "emerge": False,
        "segments": [{"duration": 4, "groups": [group]}],
    })
    return list(rows(export(session, BASE)))


def gate(depth):
    return {"rate_hz": 10, "depth": depth, "duty": 0.5}


def split(left, right):
    return {"left": {"rate_hz": 3, "depth": left}, "right": {"rate_hz": 5, "depth": right}}


@dataclass(frozen=True)
class StandInGroup:
    """The settings of a Farfield tone group, so these tests run without Farfield."""
    name: str = "tone"
    beat: float = 0.0
    carrier_base: float = 200.0
    pairs: int = 1
    harmonics: tuple = (1.0,)
    level_db: float = 0.0
    pairs_spec: object = None
    high_ear: str = "right"
    tremolo: object = None
    gate: object = None
    rotation: object = None
    placement: object = None
    fm: object = None
    sam: object = None
    ear_levels_db: tuple = (0.0, 0.0)
    added_later: object = None


def described(**settings):
    group = StandInGroup(pairs_spec=(SimpleNamespace(kind="mono"),), **settings)
    timeline = SimpleNamespace(
        layers=[SimpleNamespace(group=group, start_sample=0, n_samples=192000)],
        pink_layers=[], texture_layers=[], sample_rate=48000,
    )
    voice = SimpleNamespace(freq_start=300.0, freq_end=300.0, ear="both", key=(0,))
    session = SimpleNamespace(name="demo", title="Demo", fidelity="original")
    return list(rows(describe(session, timeline, lambda _: [voice], BASE)))


class TestSettings(unittest.TestCase):
    def test_every_setting_the_exporter_cannot_describe_is_refused(self):
        for name in ("fm", "placement", "rotation", "sam", "added_later"):
            with self.subTest(name=name), self.assertRaisesRegex(
                ValueError, f"^unsupported session features: {name}$"
            ):
                described(**{name: object()})

    def test_several_refused_settings_are_all_named(self):
        with self.assertRaisesRegex(ValueError, "features: fm, sam$"):
            described(fm=object(), sam=object())

    def test_levels_are_left_out_without_stopping_the_export(self):
        for settings in ({}, {"level_db": -6.0}, {"ear_levels_db": (-1.954, 1.954)}):
            with self.subTest(settings=settings):
                self.assertEqual(described(**settings), [(BOTH, DIRECT, 300, 300, None)])


class TestExport(unittest.TestCase):
    def test_zero_gate_is_one_direct_tone(self):
        self.assertEqual(mapped(gate=gate(0)), [(BOTH, DIRECT, 300, 300, None)])

    def test_split_retains_each_steady_ear(self):
        for left, right, steady, active, rate in (
            (0, 0.5, LEFT, RIGHT, 5), (0.5, 0, RIGHT, LEFT, 3)
        ):
            with self.subTest(steady=steady):
                self.assertCountEqual(mapped(tremolo=split(left, right)), [
                    (steady, DIRECT, 300, 300, None), (active, AM, rate, rate, 300),
                ])

    def test_no_envelope(self):
        for settings in ({}, {"tremolo": split(0, 0)}, {"tremolo": {"depth": 0, "rate_hz": 7}}):
            self.assertEqual(mapped(**settings), [(BOTH, DIRECT, 300, 300, None)])

    def test_real_gate_also_covers_the_side_without_tremolo(self):
        self.assertCountEqual(mapped(gate=gate(1), tremolo=split(0, 0.5)), [
            (BOTH, AM, 10, 10, 300), (RIGHT, AM, 5, 5, 300),
        ])

    def test_two_active_sides(self):
        self.assertCountEqual(mapped(tremolo=split(0.5, 0.5)), [
            (LEFT, AM, 3, 3, 300), (RIGHT, AM, 5, 5, 300),
        ])

    def test_explicit_pair_keeps_beat_on_both_sides(self):
        self.assertCountEqual(mapped(pairs=[{"left": 100, "right": 104.1}],
                                     tremolo=split(0.5, 0)), [
            (LEFT, BEAT, 4.1, 4.1, 100), (RIGHT, BEAT, 4.1, 4.1, 104.1),
            (LEFT, AM, 3, 3, 100),
        ])

    def test_sam_is_never_exported_as_a_beat(self):
        with self.assertRaisesRegex(ValueError, "unsupported session features: sam"):
            mapped(sam={"carrier_hz": 300, "rate_hz": 40, "depth_rad": 0.1})

    def test_rotation_is_never_silently_discarded(self):
        with self.assertRaisesRegex(ValueError, "unsupported session features: rotation"):
            mapped(rotation={"period_s": 5, "phase_deg": 0, "depth": 0.5})

    def test_stack(self):
        self.assertCountEqual(mapped(beat=4, carrier_base=200, pairs=2), [
            (LEFT, BEAT, 4, 4, 200), (LEFT, BEAT, 4, 4, 204),
            (RIGHT, BEAT, 4, 4, 204), (RIGHT, BEAT, 4, 4, 208),
        ])

    def test_gliding_carriers_have_no_fixed_carrier(self):
        self.assertCountEqual(mapped(pairs=[{"center": 200, "beat": {"from": 10, "to": 4}}]), [
            (LEFT, BEAT, 4, 10, None), (RIGHT, BEAT, 4, 10, None),
        ])

    def test_cli_writes_both_ears_and_protects_existing_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "plan.ttl"
            args = [str(EXAMPLE), str(out), "--base", BASE]
            main(args)
            data = out.read_text(encoding="utf-8")
            self.assertCountEqual(rows(data), [
                (LEFT, DIRECT, 300, 300, None), (RIGHT, AM, 5, 5, 300),
            ])
            labels = list(Graph().parse(data=data, format="turtle").objects(None, RDFS.label))
            self.assertFalse(any("both ears" in label for label in labels))
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                main(args)
            self.assertEqual(error.exception.code, 2)
            self.assertEqual(data, out.read_text(encoding="utf-8"))

    def test_invalid_base_creates_no_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "invalid.ttl"
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                main([str(EXAMPLE), str(out), "--base", "invalid"])
            self.assertEqual(error.exception.code, 2)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
