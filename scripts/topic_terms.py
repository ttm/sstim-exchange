"""Build the offline topic list from an unpacked, versioned SSTIM Reference API."""
import json
from pathlib import Path
import sys

VERSION = "0.22.0"
SCHEME = "https://w3id.org/sstim/vocab#TechniqueScheme"
OUTPUT = Path(__file__).resolve().parents[1] / "docs/topics/terms.js"


def extract(directory):
    index = json.loads((directory / "index.json").read_text(encoding="utf-8"))
    if index["release"] != VERSION or index["status"] != "released":
        raise ValueError(f"Expected SSTIM release {VERSION}")
    selected = []
    for item in index["terms"]:
        if item["kind"] != "concept" or item["deprecated"]:
            continue
        detail = json.loads((directory / item["path"]).read_text(encoding="utf-8"))
        if detail["version"] != VERSION or detail["iri"] != item["iri"]:
            raise ValueError(item["iri"])
        if not any(r["relation"] == "inScheme" and r["iri"] == SCHEME
                   for r in detail.get("relationships", [])):
            continue
        selected.append({k: item[k] for k in ("label", "iri", "definition", "path")})
    if len(selected) != 39 or len({t["iri"] for t in selected}) != len(selected):
        raise ValueError("Unexpected coverage for TechniqueScheme in 0.22.0")
    return sorted(selected, key=lambda x: x["label"].casefold())


if __name__ == "__main__":
    terms = extract(Path(sys.argv[1]))
    data = json.dumps(terms, ensure_ascii=False, indent=2)
    OUTPUT.write_text(
        f"// SSTIM {VERSION}, TechniqueScheme. CC BY 4.0. See README.md and scripts/topic_terms.py.\n"
        f"const techniques = {data};\n"
        "if (typeof module !== 'undefined') module.exports = techniques;\n",
        encoding="utf-8",
    )
