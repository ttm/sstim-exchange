# SSTIM stimulus exchange examples

These eight Turtle files describe 11 nominal stimuli across 39 channels. They were generated while testing five proposed integrations. All record identifiers use example.org. The files are examples from the contributor, with no endorsement or adoption implied by the upstream projects. No participant records or measured exposures are included.

## What does 10 Hz mean?

Open the two mixer files for the alpha preset. In `mixer-binaural.ttl`, the left and right carriers are 211 and 221 Hz. They share a 10 Hz difference signal. In `mixer-iso.ttl`, a 10 Hz envelope modulates one 216 Hz carrier. In `slab-am.ttl`, the 10 Hz rate accompanies a 500 Hz carrier. The Core file leaves the mechanism unspecified, which the query preserves.

To compare them, install `sstim==0.5.1` in a Python 3.10+ environment and run this from the extracted directory. The query stays local.

```python
from pathlib import Path
from rdflib import Graph

graph = Graph()
for path in Path(".").glob("*.ttl"):
    graph.parse(path, format="turtle")
for channel, carrier, mechanism in graph.query(Path("compare-10-hz.rq").read_text()):
    mode = str(mechanism).split("#")[-1] if mechanism else "unspecified"
    print(channel, float(carrier), mode)
```

## Contents

| File | Profile | Source and scope |
|---|---|---|
| `flickers-layout.ttl` | Full | FlickersOnTop root `Flickers.xml`. Eight sine targets at 1 Hz with repeated names, identified by row. |
| `two-targets.ttl` | Full | Synthetic FlickersOnTop XML fields. The first sine target is 12.6 Hz at 90°, the second 8.2 Hz at −45°. In reverse order, MetaBCI’s proposed reader returns 8.2 and 12.6 Hz with phases of 1.75π and 0.5π. |
| `brainstim-grid.ttl` | Full | The 20-target BrainStim demo grid. Frequency increases by 0.4 Hz from 8 to 15.6 Hz. Phase advances by 0.35π modulo 2π. Each target lasts two seconds. |
| `mixer-binaural.ttl` | Full | Mixer alpha preset with duration set to 600 seconds. |
| `mixer-iso.ttl` | Full | Same preset and duration, with low mode set to iso. |
| `mixer-pulses.ttl` | Full | Mixer theta preset with low mode set to iso and carrier set to 200 Hz. |
| `slab-am.ttl` | Core | Generated half-second AM tone. The saved WAV had 4,000 frames at 8 kHz, with spectral peaks at 490, 500 and 510 Hz. |
| `oddball-tones.ttl` | Core | Four records from the Coder and Builder settings. Each has numeric frequency and duration. Cosine ramps, sample rate and digital amplitude are in the descriptions. |

## Check the records

`validation.json` includes the SHA-256 digest of every Turtle file and the validation result from the released Python client, checked against the cached SSTIM 0.22.0 modules. The client checks the selected profile, term containment and namespace use. It does not assess physical output, efficacy or experimental equivalence. To repeat a check, choose the profile from the table. The first run downloads the validation rules.

```sh
sstim validate two-targets.ttl --profile full --version 0.22.0
sstim validate oddball-tones.ttl --profile core --version 0.22.0
```

## Sources and proposed code

| Pull request | Upstream revision | Tested PR revision |
|---|---|---|
| [neuroergoISAE/FlickersOnTop](https://github.com/neuroergoISAE/FlickersOnTop/pull/7) | [06a7c133](https://github.com/neuroergoISAE/FlickersOnTop/tree/06a7c133b5c91ac68ee2f5795eb8199f7efe96c4) | [74a743be](https://github.com/ttm/FlickersOnTop/commit/74a743bee173090561afc397f73e5472cd2f9879) |
| [TBC-TJU/MetaBCI](https://github.com/TBC-TJU/MetaBCI/pull/122) | [83a9fe4e](https://github.com/TBC-TJU/MetaBCI/tree/83a9fe4e94583e43a5d93274dc3fd041f076523c) | [fdae49dd](https://github.com/ttm/MetaBCI/commit/fdae49dd41657a38d972f73a5187a0f9020614c6) |
| [Hinson0820/Binaural-Beats-Mixer](https://github.com/Hinson0820/Binaural-Beats-Mixer/pull/1) | [91fce2f8](https://github.com/Hinson0820/Binaural-Beats-Mixer/tree/91fce2f80657adf0c8595210285975b67db66558) | [fdae1b73](https://github.com/ttm/Binaural-Beats-Mixer/commit/fdae1b739768af8d4b50538d9d26f98e867fea7f) |
| [DrMarc/slab](https://github.com/DrMarc/slab/pull/80) | [d84fbfd0](https://github.com/DrMarc/slab/tree/d84fbfd01ace3225bb1f75106df7c70d2d2408f1) | [6f61072c](https://github.com/ttm/slab/commit/6f61072c774e73fae09141038259d825b519ba34) |
| [mrribbits/Auditory-Oddball-Psychopy](https://github.com/mrribbits/Auditory-Oddball-Psychopy/pull/1) | [7f3e0ea4](https://github.com/mrribbits/Auditory-Oddball-Psychopy/tree/7f3e0ea4146ae285d83a139caad6e9de1103a2c7) | [b6d48067](https://github.com/ttm/Auditory-Oddball-Psychopy/commit/b6d48067112d2daccceb17151e4ee284233660ff) |

The [SSTIM vocabulary](https://w3id.org/sstim) is published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [Python client](https://pypi.org/project/sstim/0.5.1/) and ontology have separate versions.
