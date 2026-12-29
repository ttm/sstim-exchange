"""Run from this directory with python3 -m unittest -v."""
import json
from pathlib import Path
import re
import struct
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

    def test_platform_snapshot(self):
        page = (HERE / "index.html").read_text(encoding="utf-8")
        rows = json.loads(page.split('id="records">\n', 1)[1].split("</script>", 1)[0])
        self.assertEqual(len({r["iri"] for r in rows}), 4)
        web = [r for r in rows if "Web" in r["platforms"]]
        self.assertCountEqual([r["name"] for r in web], ["BSC Lab", "BioSynCare", "Patch Studio"])
        self.assertEqual([r["name"] for r in web if {"iOS", "Android"}.intersection(r["platforms"])],
                         ["BioSynCare"])
        for row in rows:
            self.assertTrue(row["profile"].startswith("https://w3c-cg.github.io/sstim/implementation/"))

    def test_mentions_and_support(self):
        graph = json.loads((HERE / "pad.jsonld").read_text(encoding="utf-8"))["@graph"]
        guides = {n["@id"]: n["text"].lower() for n in graph if "text" in n}
        items = [n for n in graph if "version" in n]
        for phrase, feature, counts in [
            ("mechanical vibration", "vibration", (0, 2, 0)),
            ("vibrate", "vibration", (2, 2, 0)),
            ("light output", "light", (2, 0, 2)),
        ]:
            with self.subTest(phrase=phrase):
                self.assertEqual((
                    sum(phrase in guides[i["source"]] for i in items),
                    sum(FEATURES[feature] in i["documented"] for i in items),
                    sum(FEATURES[feature] in i["excluded"] for i in items),
                ), counts)

    def test_links_and_preview(self):
        page = (HERE / "index.html").read_text(encoding="utf-8")
        targets = set(re.findall(r' id="([^"]+)"', page))
        self.assertTrue({"demo", "services", "configuration", "evidence"} <= targets)
        for anchor in re.findall(r' href="#([^"]+)"', page):
            self.assertIn(anchor, targets)
        self.assertIn('property="og:image" content="https://ttm.github.io/sstim-exchange/product/preview.png"', page)
        png = (HERE / "preview.png").read_bytes()
        self.assertEqual(png[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", png[16:24]), (1200, 630))


if __name__ == "__main__":
    unittest.main()
