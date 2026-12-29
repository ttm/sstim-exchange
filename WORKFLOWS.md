# Three ways to review a stimulus description

Use an assistant with SSTIM Reference or a local client. The prompts are optional. The commands work without an AI account. Use only material you are allowed to share. Keep unpublished excerpts and participant data off public services.

## 1 · Turn a methods excerpt into a checked record

This example covers one amplitude-modulated sound with a fixed rate. Provide [the synthetic excerpt](methods.txt), the source URL and this prompt.

> Identify the modulation rate, carrier frequency and duration. Return JSON with keys source, rate, carrier and duration. Copy the supplied HTTPS source exactly. For quantities use short literal excerpts in Hz, ms or s. Use null for unknowns. Keep carrier pitch separate from envelope rate. If the sound is outside this model or values conflict, stop and ask for review.

Compare the proposed JSON with [the reviewed example](extraction.json) and the original source. After checking each role and unit, run the command with a fresh output name and a unique base.

```sh
python methods.py encode methods.txt extraction.json example.ttl --base https://example.org/studies/demo/am/
```

The script verifies the literal evidence, converts 500 ms to 0.5 s, links the source and checks Core conformance. The 10 Hz rate and 500 Hz carrier occupy separate fields. A person must still verify the source and meaning. Swapping the two quoted rates could pass both string matching and structural validation. The Core example leaves the rendering mechanism implicit. Do not treat it as a complete synthesis recipe.

## 2 · Compare two published protocols

```sh
python methods.py compare
```

> Read the printed fields alongside the two cited records. Make one row per active condition with population, visual rate, sound modulation rate, carrier where stated, session length and course length. Preserve units. Cite the source record for every row. Keep comparisons descriptive and flag fields whose interpretation depends on the paper.

The bundled [Martorell](studies/martorell-2019-40hz-audiovisual.ttl) and [Chan](studies/chan-2022-40hz-audiovisual-daily-home-use.ttl) records each describe 40 Hz light and sound for 3,600 seconds. Their populations and courses differ. Martorell's record describes mice over seven days and Chan's describes people over six months. Keep the 10 kHz carrier specific to the Martorell tone channel. Matching rates establish neither equivalent exposures nor similar effects. This reader is limited to the active-channel and schedule structure of these two records.

## 3 · Ask what a replication needs

```sh
python methods.py gaps data/two-targets.ttl
```

> For each flagged channel, turn the predicate into a question for the experimenter. Distinguish a missing field in the file from information that may be available in the full protocol, code or measurement logs. Do not supply defaults.

The script tests direct channel properties for duration, initial phase and intended modality. Both targets prompt a duration question. For this layout, check the experiment schedule before concluding that timing is unknown. A checker for these three fields cannot establish general reproducibility.

## When a search returns nothing

```sh
python search.py
python search.py --offline
```

These eleven synthetic phrases exercise the pinned 0.22.0 catalogue. Run once online to populate the cache. For a missed phrase, inspect a shorter term and its definition. For example, try “haptic” for “haptics” or “steady-state” for “SSVEP”, then select the visual phenomenon only if that is what the source means. Related matches need human review. They are never substituted automatically. The script reads no user queries or analytics.
