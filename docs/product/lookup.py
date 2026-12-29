"""Offline buyer lookup for the compact pad.jsonld example. Python 3.10+."""
import argparse
import json
from pathlib import Path

DEMO = "https://example.org/pad/"
SSTIM = "https://w3id.org/sstim/exposure#"
FEATURES = {
    "vibration": SSTIM + "mediumMechanicalVibration",
    "light": SSTIM + "mediumVisualLight",
    "sync": DEMO + "pairedTiming",
}
CABLE = ("yes", "no", "unknown")


def read_catalog(path=Path(__file__).with_name("pad.jsonld")):
    """Read only this example's local layout. Never fetch a context or URL."""
    catalog = json.loads(path.read_text(encoding="utf-8"))
    fields = catalog["@context"]
    for field in ("documented", "excluded", "requiresLink"):
        if fields[field] != {"@id": DEMO + field, "@type": "@id"}:
            raise ValueError(f"Unexpected context for {field}")
    graph = catalog["@graph"]
    nodes = {row["@id"]: row for row in graph}
    if len(nodes) != len(graph):
        raise ValueError("Duplicate identifier")
    result = {}
    for item in graph:
        if item["@type"] != "https://schema.org/Product":
            continue
        version = item["version"]
        if version in result or item["name"] != "Demo Pad One":
            raise ValueError("Expected one Demo Pad One per controller version")
        source = nodes.get(item["source"])
        if not source or not source.get("text") or item["source"] != DEMO + "guide/" + version:
            raise ValueError("Missing or mismatched guide")
        documented = set(item["documented"])
        if documented.intersection(item["excluded"]):
            raise ValueError("Conflicting evidence")
        if not documented.issuperset(item["requiresLink"]):
            raise ValueError("A requirement needs a documented feature")
        result[version] = item
    return result


def lookup(records, version, question, cable="unknown"):
    """Keep unknown evidence separate from an explicit exclusion."""
    if question not in FEATURES or cable not in CABLE:
        raise ValueError("Unrecognized question or cable state")
    item = records.get(version)
    if not item:
        return "unknown"
    feature = FEATURES[question]
    if feature in item["excluded"]:
        return "excluded"
    if feature not in item["documented"]:
        return "unknown"
    if question == "sync" and FEATURES["vibration"] not in item["documented"]:
        return "unknown"
    if feature in item["requiresLink"]:
        return {"yes": "documented", "no": "excluded", "unknown": "conditional"}[cable]
    return "documented"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Controller version, for example 1.1")
    parser.add_argument("question", choices=FEATURES)
    parser.add_argument("cable", choices=CABLE, nargs="?", default="unknown")
    args = parser.parse_args()
    records = read_catalog()
    print(lookup(records, args.version, args.question, args.cable))
    if args.version in records:
        print("Source", records[args.version]["source"])
