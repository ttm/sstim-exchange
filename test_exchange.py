import hashlib
import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from xml.etree import ElementTree as ET

from rdflib import Graph

from exchange import ROOT
from export_sstim import describe
from methods import S, compare, encode, gaps, read_value
from ssvep_targets import load_targets


class Checks(unittest.TestCase):
    def test_records(self):
        manifest = json.loads((ROOT / "data/validation.json").read_text())
        for row in manifest["files"]:
            data = (ROOT / "data" / row["file"]).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), row["sha256"])
            g = Graph().parse(data=data, format="turtle")
            self.assertEqual(len(g), row["triples"])

    def test_invalid_export(self):
        xml = ET.parse(ROOT / "targets.xml").getroot()
        xml.find("Flicker/Type").text = "Unknown"
        with self.assertRaises(ValueError):
            describe(xml, "https://example.org/test/")

    def test_label_mismatch(self):
        # Skip expensive profile validation here to isolate the reader's checks.
        with patch("ssvep_targets.check_layout"), self.assertRaisesRegex(ValueError, "labels"):
            load_targets(ROOT / "data/two-targets.ttl", ["1. first"] * 2)

    def test_quotes(self):
        for text, value in [("110 Hz", "10 Hz"), ("-10 Hz", "10 Hz"),
                            ("0 Hz", "0 Hz"), ("10 Hz", "20 Hz")]:
            with self.assertRaises(ValueError):
                read_value(text, value, ("Hz",))

    def test_reviewed_input(self):
        data = json.loads((ROOT / "extraction.json").read_text())
        excerpt = (ROOT / "methods.txt").read_text()
        g = encode(excerpt, data, "https://example.org/test/")
        self.assertEqual(float(next(g.objects(None, S.channelDurationSeconds))), 0.5)
        self.assertEqual(float(next(g.objects(None, S.renderingCarrierHz))), 500)
        self.assertEqual(float(next(g.objects(None, S.hzMin))), 10)
        data["rate"] = None
        with self.assertRaises(ValueError):
            encode(excerpt, data, "https://example.org/test/")

    def test_compare_and_review(self):
        out = StringIO()
        with redirect_stdout(out):
            for path in (ROOT / "studies").glob("*.ttl"):
                compare(path)
        self.assertEqual(out.getvalue().count("40.0 Hz"), 4)
        self.assertIn("unitMonth", out.getvalue())
        self.assertIn("unitDay", out.getvalue())
        out = StringIO()
        with redirect_stdout(out):
            gaps(ROOT / "data/two-targets.ttl")
        self.assertEqual(out.getvalue().count("Check"), 2)
        self.assertEqual(out.getvalue().count("channelDurationSeconds"), 2)


if __name__ == "__main__":
    unittest.main()
