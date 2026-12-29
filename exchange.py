"""Run the two proposed adapters on a synthetic, non-rendering fixture."""
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import numpy as np
from rdflib import Graph

from export_sstim import describe
from ssvep_targets import check_layout, load_targets

ROOT = Path(__file__).resolve().parent


def run():
    layout = ET.parse(ROOT / "targets.xml").getroot()
    graph = describe(layout, "https://example.org/stimuli/transfer/")
    check_layout(graph)
    snapshot = Graph().parse(data=(ROOT / "data/two-targets.ttl").read_bytes(),
                             format="turtle")
    if not graph.isomorphic(snapshot):
        raise ValueError("Export differs from data/two-targets.ttl")
    labels = ["2. second", "1. first"]
    with TemporaryDirectory() as folder:
        path = Path(folder) / "layout.ttl"
        path.write_text(graph.serialize(format="turtle"), encoding="utf-8")
        rates, offsets = load_targets(path, labels)
    np.testing.assert_allclose(rates, [8.2, 12.6])
    np.testing.assert_allclose(offsets, [1.75, 0.5])
    print("SSTIM Full 0.22.0 passed on export and import.")
    for label, rate, phase in zip(labels, rates, offsets, strict=True):
        print(f"{label:12}  {rate:4.1f} Hz   {phase:g} × π")


if __name__ == "__main__":
    run()
