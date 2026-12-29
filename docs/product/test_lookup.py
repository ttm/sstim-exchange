"""Run from this directory with python3 -m unittest -v."""
import json
from pathlib import Path
import tempfile
import unittest

from lookup import FEATURES, lookup, read_catalog

HERE = Path(__file__).parent


class TestGuide(unittest.TestCase):
    def test_answers(self):
        records = read_catalog()
        # The source guides, in order of cable connected, absent and unsure.
        for version in ("1.0", "1.1", "2.0"):
            for question in FEATURES:
                expected = {
                    "vibration": ["documented"] * 3,
                    "light": ["excluded"] * 3,
                    "sync": (["documented", "excluded", "conditional"]
                             if version == "1.1" else ["unknown"] * 3),
                }[question] if version != "2.0" else ["unknown"] * 3
                with self.subTest(version=version, question=question):
                    self.assertEqual(
                        [lookup(records, version, question, cable)
                         for cable in ("yes", "no", "unknown")],
                        expected,
                    )

    def test_evidence_errors(self):
        for fault in ("conflict", "source", "duplicate", "condition", "context"):
            doc = json.loads((HERE / "pad.jsonld").read_text(encoding="utf-8"))
            pad = doc["@graph"][0]
            if fault == "conflict":
                pad["documented"].append(FEATURES["light"])
            elif fault == "source":
                pad["source"] = doc["@graph"][1]["source"]
            elif fault == "duplicate":
                doc["@graph"].append(pad)
            elif fault == "condition":
                pad["requiresLink"].append(FEATURES["sync"])
            else:
                doc["@context"]["excluded"] = "urn:wrong"
            with self.subTest(fault=fault), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "changed.jsonld"
                path.write_text(json.dumps(doc), encoding="utf-8")
                with self.assertRaises(ValueError):
                    read_catalog(path)

    def test_offline_copies(self):
        page = (HERE / "index.html").read_text(encoding="utf-8")
        for key, filename in [("catalog", "pad.jsonld"), ("turtle", "pad.ttl")]:
            embedded = page.split(f'id="{key}">\n', 1)[1].split("</script>", 1)[0]
            self.assertEqual(embedded, (HERE / filename).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
