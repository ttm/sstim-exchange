# Can we change target order without losing phase?

**[Try the exchange in your browser](https://ttm.github.io/sstim-exchange/)** · No installation required. Change either starting angle, swap event order and download the XML, Turtle and expected results. The [single HTML file](docs/index.html) also works offline.

**[Can AI find and explain your sensory product?](https://ttm.github.io/sstim-exchange/product/)** · Filter published records by platform. See why a search for “light output” finds two manuals even though both rule it out. Try a pair of AI prompts or [run the Python lookup](docs/product/) to check a buyer’s question against a specific version.

[Watch the 35-second walkthrough](https://raw.githubusercontent.com/ttm/sstim-exchange/main/walkthrough.mp4) · [Run the notebook in Colab](https://colab.research.google.com/github/ttm/sstim-exchange/blob/main/exchange.ipynb) · [Download the examples](https://github.com/ttm/sstim-exchange/archive/refs/heads/main.zip)

A layout editor writes starting angles in degrees. An analysis pipeline expects phase in multiples of π and the events in a different order. This example uses a small [SSTIM](https://w3id.org/sstim) file to carry each target's identity, rate, waveform and phase between the two.

The [FlickersOnTop exporter](https://github.com/neuroergoISAE/FlickersOnTop/pull/7) and [MetaBCI reader](https://github.com/TBC-TJU/MetaBCI/pull/122) are **proposed contributions**. These standalone copies run without either application. The test uses synthetic input and presents no stimulus.

| Target in [XML](targets.xml) | Rate | Angle | [SSTIM cycles](data/two-targets.ttl) | Event order | MetaBCI phase |
|---|---:|---:|---:|---:|---:|
| 1. first | 12.6 Hz | 90° | 0.25 | 2 | 0.5π |
| 2. second | 8.2 Hz | −45° | 0.875 | 1 | 1.75π |

## Reproduce the exchange

Use Python 3.10+ in a fresh environment. The first run downloads SSTIM validation rules for 0.22.0. The Python package has its own version.

```sh
python -m pip install -r requirements.txt
python exchange.py
python -m unittest -v
```

1. The exporter reads a minimal subset of a saved layout. It numbers the names so that repeated names remain distinguishable. It normalizes −45° to 315° and divides by 360.
2. The script checks the graph against SSTIM Full and the saved example, then writes a temporary Turtle file.
3. The reader validates the file, accepts only fixed sinusoidal luminance targets and retrieves the channels by label. Multiplying cycles by two gives the phase coefficient in units of π.
4. NumPy checks both arrays against independently specified expectations. RDF statement order plays no role.

```text
SSTIM Full 0.22.0 passed on export and import.
2. second      8.2 Hz   1.75 × π
1. first      12.6 Hz   0.5 × π
```

**Try changing the answer.** In [the notebook](exchange.ipynb), set `second_degrees = 180` and rerun from that cell. The first result should now be 1π. Change the second waveform to Square to see the reader reject a layout that the exporter can represent.

Geometry, calibrated luminance, monitor refresh, trial scheduling, measured display timing and participant responses lie outside this test. The complete XML and experiment logs remain essential. The two rows above and the numbered steps also serve as a text version of the silent video.

## Add a topic to your guide or code example

The [SSTIM topic builder](https://ttm.github.io/sstim-exchange/topics/) creates a Schema.org field or a complete JSON-LD script. Choose from 39 techniques, check your markup in the browser and compare two topic fields published by audiojs. [See the source and tests](docs/topics/).

## Explore more data

* [Export a Farfield session](adapters/farfield/) as SSTIM without rendering audio. See how a split tremolo leaves one ear steady while the other carries a 5 Hz modulation.
* [Eight downloadable Turtle examples](data/) contain 11 stimulus descriptions and 39 channels from five proposed integrations. Run [a local query](data/compare-10-hz.rq) to see how 10 Hz can describe different things.
* [Three workflows for research assistants](WORKFLOWS.md) cover method extraction with source checks, comparison across publications and questions for replication.
* [A short technical report](REPORT.md) describes the test design, failure cases and limitations. [Report an independent replication or mismatch](https://github.com/ttm/sstim-exchange/issues/new?template=replication.md) with the tool, version, settings and observed values. Please use synthetic inputs with public provenance.

## Open project support and independent services

- [Support SSTIM on Open Collective](https://opencollective.com/sstim-open-sensory-stimulation) or [sponsor the maintainer on GitHub](https://github.com/sponsors/ttm). Everyone can use these examples for free.
- [Ask about paid product integration](https://ttm.github.io/sstim-exchange/product/#services) if you need a searchable record for a model and a private comparison of AI answers against your manuals. Independent consulting carries no listing or review privileges.

## Provenance and reuse

This is a contributor demonstration by the SSTIM maintainer, prepared with OpenAI Codex. It carries no upstream endorsement. See [the data guide](data/README.md) for all upstream and proposed revisions. The two standalone adapter files come from the contributor's own proposed changes. The example code is available under [Apache 2.0](LICENSE). Original example data, documentation and video are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The two files in [studies](studies/) are unmodified [SSTIM protocol records](https://github.com/w3c-cg/sstim/tree/f2ec6149182ac3064b62aa95463bfd31a7865bad/static/ontology/instances/protocols) by [Renato Fabbri](https://orcid.org/0000-0002-9699-629X), CC BY 4.0. Each preserves its own provenance. The source papers are [Martorell et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6774262/) and [Chan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9714926/).
