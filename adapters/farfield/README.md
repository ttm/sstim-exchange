# Export Farfield sessions as SSTIM

Which ear receives a steady tone when only one side has tremolo? The [example session](example.yaml) starts with one 300 Hz mono carrier. A 10 Hz gate has zero depth, and the tremolo has zero depth on the left. The [resulting Turtle file](example.ttl) gives a second tool two channels to inspect.

| Ear | Rendering | Frequency | Duration |
|---|---|---|---|
| Left | Direct tone | 300 Hz | 4 s |
| Right | Amplitude modulation | 5 Hz tremolo on a 300 Hz carrier | 4 s |

There is no 10 Hz pulse. You can compare the ear assignments with other tools using the same [SSTIM](https://w3id.org/sstim) vocabulary. A search or AI assistant can follow `hasBodyPlacement`, `hasSignalRendering` and `rendersSignal` to check the answer against the file.

## Run it

This [standalone script](export_sstim.py) lives outside Farfield. It uses Farfield’s own session reader, timing calculations and fundamental voices. It reads YAML because the rendered JSON sidecar at the tested revision omits split tremolo settings. It writes metadata offline without rendering sound, changing Farfield’s CLI or adding any dependency to Farfield.

Use Python 3.11+ in a separate environment. Start with a trusted [Farfield checkout at 570a4c0](https://github.com/kybos-science/farfield/tree/570a4c07f47d9ce4d908ab3aff8858ea83ce485f) and run the following from the folder containing this README. Point `FARFIELD_ROOT` to the checkout containing the `farfield/` package and `presets/` directory. Only the metadata modules need to be importable.

```sh
python -m pip install sstim==0.5.1 'PyYAML>=6,<7'
export FARFIELD_ROOT=/path/to/farfield
export PYTHONPATH="$FARFIELD_ROOT"
python export_sstim.py example.yaml result.ttl --base https://example.org/plan/a/
python test_export.py -v
```

For another session, substitute its YAML file and a new output path. Use a distinct base URL ending in `/` or `#` for each session. If the YAML uses a hold segment, pass the same total duration as the render, for example `--duration 15:00`. The exporter refuses to overwrite an existing file.

## What survives the exchange

* Stack, center, explicit and mono carriers, binaural differences, gates, tremolo and noise bands. Signal ranges use Hz. Layer durations use seconds.
* A gate or tremolo at zero depth contributes no modulation. For split tremolo, an unmodulated ear retains its direct tone. A gate with positive depth still applies to both ears.
* Varying carriers, layer start times and envelope details such as depth, duty and edge time appear in labels. The export omits levels (including gains set per ear), harmonic partials, interactions between stacked carriers, fades, noise movement and filtering. It describes settings and cannot establish measured output.
* The script rejects sessions containing spatial angle modulation (SAM), rotation, placement crossfeed or carrier frequency modulation (`fm`, which Farfield added on 31 December 2026). It also rejects any other tone-group setting it does not know, so a setting Farfield adds later stops the export instead of being dropped silently. A group with no fundamental voice is rejected too.

## Check the result

The [tests](test_export.py) read the RDF back by ear, mechanism, rate and carrier. They cover the [two edge cases raised in Farfield #7](https://github.com/txus/farfield/pull/7#issuecomment-8232182855), both directions of the split, active gates, glides, unsupported features and file handling.

`python test_export.py TestSettings` checks the refusals and needs no Farfield checkout.

All 15 tests passed on 1 January 2027 with Python 3.12 and 3.14, PyYAML 6.0.5 and sstim 0.5.1, against the Farfield metadata modules at the revision above and at [019fb80](https://github.com/kybos-science/farfield/tree/019fb804f3b274359e13e8cc9ca3b8fcaf9701f3), the one first tested.

| Farfield | Bundled presets | Exported | Rejected |
|---|---|---|---|
| 570a4c0, 31 December 2026 | 30 | 22 | 3 with SAM, 4 with rotation and placement, 1 with rotation |
| 019fb80 | 19 | 12 | 3 with SAM, 4 with rotation and placement |

The combined graph of each set of exports passed SSTIM Full 0.22.0 validation. No renderer or playback was involved.

To repeat the preset check with a local checkout, run the following in the same environment. Validation may download the public SSTIM rules on first use.

```sh
python - <<'PY'
import os
from pathlib import Path
from rdflib import Graph
import sstim
from farfield.session import load_session
from export_sstim import export

root = Path(os.environ["FARFIELD_ROOT"])
graph = Graph()
exported = skipped = 0
for path in sorted((root / "presets").glob("*.yaml")):
    session = load_session(path)
    try:
        text = export(session, f"https://example.org/farfield/{path.stem}/")
    except ValueError as exc:
        if not str(exc).startswith("unsupported session features:"):
            raise
        print(path.name, exc)
        skipped += 1
        continue
    graph += Graph().parse(data=text, format="turtle")
    exported += 1
print(exported, "exported,", skipped, "unsupported")
assert (exported, skipped) == (22, 8)
report = sstim.validate(graph, profile="full", version="0.22.0")
print(report)
assert report.ok
PY
```

This independent implementation adapts the exporter proposed in [Farfield #7](https://github.com/txus/farfield/pull/7). It is maintained here by the SSTIM contributor. Farfield is a separate project. See the [code license](../../LICENSE).
