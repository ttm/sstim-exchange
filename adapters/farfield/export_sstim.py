"""Export Farfield session metadata to SSTIM Turtle without rendering audio."""
from __future__ import annotations

import argparse
from dataclasses import fields
from pathlib import Path

import sstim

PLACEMENT = {"left": "ear-left", "right": "ear-right", "both": "ears"}
COVERAGE = (
    "Nominal fundamentals, binaural differences, amplitude modulation and noise bands. "
    "Layer times, varying carriers, depths and gate settings appear in labels. "
    "Omits levels, harmonics, monaural interactions, fades, noise filtering and movement."
)
# Group settings that are mapped, or that COVERAGE says are left out.
# Any other setting in use stops the export, including settings Farfield adds later.
KNOWN_SETTINGS = {
    "name", "beat", "carrier_base", "pairs", "pairs_spec", "high_ear", "tremolo", "gate",
    "harmonics", "level_db", "ear_levels_db",
}


def ends(value):
    if hasattr(value, "start") and hasattr(value, "end"):
        return value.start, value.end
    return float(value), float(value)


def describe_hz(values):
    start, stop = values
    return f"{start:g} Hz" if start == stop else f"{start:g} to {stop:g} Hz"


def beat_of(group, voice):
    if group.pairs_spec is None:
        return ends(group.beat)
    pair = group.pairs_spec[voice.key[0]]
    if pair.kind == "center":
        return ends(pair.beat)
    if pair.kind == "explicit":
        return ends(abs(pair.right - pair.left))
    return 0.0, 0.0


def modulations(group, ear):
    """Emit active envelopes only. The gate applies to both sides of a mono voice."""
    gate = group.gate
    if gate is not None and gate.depth > 0:
        yield ear, ends(gate.rate_hz), "square", (
            f"gate, duty {gate.duty:g}, depth {gate.depth:g}, edges {gate.edge_ms:g} ms"
        )

    tremolo = group.tremolo
    if hasattr(tremolo, "left") and hasattr(tremolo, "right"):
        sides = ("left", "right") if ear == "both" else (ear,)
        parts = [(side, getattr(tremolo, side)) for side in sides]
    else:
        parts = [(ear, tremolo)]
    for side, part in parts:
        if part is not None and part.depth > 0:
            yield side, ends(part.rate_hz), "sine", f"tremolo, depth {part.depth:g}"


def direct_ears(ear, active):
    """A split envelope on one side leaves a direct tone on the other side."""
    covered = {side for side, *_ in active}
    if not covered:
        return (ear,)
    if ear != "both" or "both" in covered:
        return ()
    return tuple(side for side in ("left", "right") if side not in covered)


def export(session, base):
    from farfield.timeline import resolve
    from farfield.voices import fundamental_voices

    return describe(session, resolve(session), fundamental_voices, base)


def describe(session, timeline, voices_for, base):
    """Read resolved metadata. The mapping itself needs no renderer or audio engine."""
    unsupported = sorted({
        field.name for layer in timeline.layers for field in fields(layer.group)
        if field.name not in KNOWN_SETTINGS
        and getattr(layer.group, field.name) != field.default
    })
    if unsupported:
        raise ValueError("unsupported session features: " + ", ".join(unsupported))
    beds = timeline.pink_layers + timeline.texture_layers
    plan = sstim.Stimulus(
        base, label=session.title, regime="stochastic" if beds else "determinate",
        description=f"Farfield session {session.name!r}, fidelity {session.fidelity}. {COVERAGE}",
    )
    signals = {}

    def add(label, ear, duration, bounds, shape, mechanism, carrier=None):
        low, high = sorted(round(abs(value), 6) for value in bounds)
        if bounds[0] * bounds[1] < 0:
            low = 0.0
        key = low, high, shape
        if key not in signals:
            signals[key] = plan.signal(hz_min=low, hz_max=high, shape=shape)
        plan.channel(
            f"{label} ({'both ears' if ear == 'both' else ear + ' ear'})",
            signal=signals[key], seconds=duration, placement=PLACEMENT[ear],
            modality="auditory", medium="air-conducted-sound", mechanism=mechanism,
            parameter="frequency" if mechanism == "binaural-beat" else "amplitude",
            carrier_hz=carrier,
        )

    def span(layer):
        start = layer.start_sample / timeline.sample_rate
        duration = layer.n_samples / timeline.sample_rate
        return f"{start:g} to {start + duration:g} s", duration

    for layer in timeline.layers:
        group = layer.group
        when, duration = span(layer)
        voices = voices_for(group)
        if not voices:
            raise ValueError(f"{group.name} has no fundamental to export")
        for voice in voices:
            tone = voice.freq_start, voice.freq_end
            carrier = round(tone[0], 6) if tone[0] == tone[1] else None
            label = f"{group.name}, {when}, {describe_hz(tone)} tone"
            beat = beat_of(group, voice)
            active = list(modulations(group, voice.ear))
            if any(beat):
                add(f"{label}, {describe_hz(beat)} binaural beat", voice.ear,
                    duration, beat, "sine", "binaural-beat", carrier)
            else:
                for side in direct_ears(voice.ear, active):
                    add(label, side, duration, tone, "sine", "direct-presentation")
            for side, rate, shape, name in active:
                add(f"{label}, {describe_hz(rate)} {name}", side, duration, rate,
                    shape, "amplitude-modulation", carrier)

    for bed in beds:
        when, duration = span(bed)
        if hasattr(bed.spec, "band_hz"):
            name, band = "Noise texture", bed.spec.band_hz
        else:
            floor = 0.0 if bed.spec.algorithm == "lfsr" else 10.0
            name = f"{bed.spec.color.capitalize()} noise bed"
            band = floor, timeline.sample_rate / 2
        add(f"{name}, {when}", "both", duration, band, "noise", "direct-presentation")
    return plan.to_turtle()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path, help="Farfield session YAML")
    parser.add_argument("output", type=Path, help="new Turtle file")
    parser.add_argument("--base", required=True, help="unique session IRI ending with / or #")
    parser.add_argument("--duration", help="total time for a hold segment, in Farfield syntax")
    args = parser.parse_args(argv)
    try:
        import yaml
        from farfield.session import load_session, parse_duration
    except ImportError as error:
        parser.error(f"Make Farfield and its YAML reader available first ({error})")
    try:
        total = parse_duration(args.duration) if args.duration is not None else None
        session = load_session(args.session, total_duration_s=total)
        turtle = export(session, args.base)
        with args.output.open("x", encoding="utf-8") as file:
            file.write(turtle)
    except (OSError, KeyError, TypeError, ValueError, AttributeError,
            yaml.YAMLError, sstim.SstimError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
