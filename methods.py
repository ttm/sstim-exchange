"""Check a reviewed single-channel extraction and two published SSTIM records."""
import argparse
import json
import re
from decimal import Decimal
from pathlib import Path
from rdflib import DCTERMS, Graph, Namespace, RDFS, URIRef
import sstim

S = Namespace(sstim.TERM_NAMESPACE + "#")
E = Namespace(sstim.TERM_NAMESPACE + "/exposure#")
ROOT = Path(__file__).resolve().parent


def read_value(text, quote, units):
    if quote is None:
        return None
    if not isinstance(quote, str) or not re.search(
        r"(?<![\w.+−-])" + re.escape(quote) + r"(?!\w)", text
    ):
        raise ValueError(f"Evidence does not match the excerpt: {quote!r}")
    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?) (Hz|ms|s)", quote)
    if not match or match[2] not in units or Decimal(match[1]) <= 0:
        raise ValueError(f"Expected a positive value in {units}: {quote!r}")
    return float(Decimal(match[1]) / (1000 if match[2] == "ms" else 1))


def encode(text, proposal, base):
    if set(proposal) != {"source", "rate", "duration", "carrier"}:
        raise ValueError("Use exactly the fields in extraction.json")
    source = proposal["source"]
    if not isinstance(source, str) or not re.fullmatch(r'https://[^\s<>"{}|\\^\x60]+', source):
        raise ValueError("Supply the HTTPS source of the reviewed excerpt")
    rate = read_value(text, proposal["rate"], ("Hz",))
    duration = read_value(text, proposal["duration"], ("ms", "s"))
    carrier = read_value(text, proposal["carrier"], ("Hz",))
    if rate is None:
        raise ValueError("The modulation rate needs direct evidence")
    spec = sstim.Stimulus(base, label="Methods excerpt · amplitude modulation")
    spec.channel("Sound", signal=spec.signal(hz=rate), seconds=duration, carrier_hz=carrier)
    graph = spec.graph()
    subject, = set(graph.subjects(S.hasStimulusChannel))
    graph.add((subject, DCTERMS.source, URIRef(source)))
    report = sstim.validate(graph, profile="core", version="0.22.0")
    if not report.ok:
        raise ValueError(str(report))
    return graph


def one(g, node, key):
    value = g.value(node, key, any=False)
    if value is None:
        raise ValueError(f"Expected {key} on {node}")
    return value


def compare(path):
    g = Graph().parse(data=path.read_bytes(), format="turtle")
    protocol, = set(g.subjects(S.hasSchedule))
    schedule = one(g, protocol, S.hasSchedule)
    pop = one(g, protocol, S.hasStudyPopulation)
    print(path.name, one(g, protocol, DCTERMS.source))
    print("  Population", one(g, pop, RDFS.label))
    print("  Course", one(g, schedule, S.courseDurationValue),
          str(one(g, schedule, S.courseDurationUnit)).split("#")[-1])
    for ch in sorted(g.subjects(E.channelRole, E.roleIntendedIntervention)):
        mode = str(one(g, ch, E.perceivedModality)).split("#")[-1]
        rate_key = E.hasFlickerRateHz if mode == "modalityVisual" else E.hasModulationFrequencyHz
        print(" ", ch.split("#")[-1], mode, one(g, ch, rate_key), "Hz,",
              one(g, ch, S.channelDurationSeconds), "s")
        if mode == "modalityAuditory":
            print("    Carrier (Hz)", g.value(ch, E.hasCarrierFrequencyHz, any=False)
                  or "check the source for sound type and carrier, if applicable")


def gaps(path):
    g = Graph().parse(data=path.read_bytes(), format="turtle")
    checks = [
        (S.channelDurationSeconds, "How long was the target presented?"),
        (E.hasInitialPhase, "What was its starting phase?"),
        (E.perceivedModality, "Which sensory modality was intended?"),
    ]
    channels = sorted(set(g.objects(None, S.hasStimulusChannel)))
    if not channels:
        raise ValueError("Expected a file with stimulus channels")
    for ch in channels:
        print(one(g, ch, RDFS.label))
        for key, question in checks:
            if not any(g.objects(ch, key)):
                print("  Check", key, question)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    write = sub.add_parser("encode")
    write.add_argument("excerpt", type=Path)
    write.add_argument("reviewed", type=Path)
    write.add_argument("output", type=Path)
    write.add_argument("--base", required=True)
    sub.add_parser("compare")
    sub.add_parser("gaps").add_argument("target", type=Path)
    args = parser.parse_args()
    if args.action == "encode":
        graph = encode(args.excerpt.read_text(encoding="utf-8"),
                       json.loads(args.reviewed.read_text(encoding="utf-8")), args.base)
        with args.output.open("x", encoding="utf-8") as f:
            f.write(graph.serialize(format="turtle"))
        print("Core 0.22.0 validation passed.", args.output)
    elif args.action == "compare":
        for path in sorted((ROOT / "studies").glob("*.ttl")):
            compare(path)
    else:
        gaps(args.target)


if __name__ == "__main__":
    main()
