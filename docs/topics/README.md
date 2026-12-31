# Add a sensory technique to a page

[Open the topic builder](https://ttm.github.io/sstim-exchange/topics/) or open `index.html` with its neighboring scripts and stylesheet on disk. No installation, account, page fetch or upload is required.

1. Choose the technique the page describes. Follow **Read the release record** to check the definition and source.
2. With existing Schema.org metadata, insert the generated field into the correct object. Separate properties with commas. If the object already has an `about` property, keep it and append the new term in an array. With no existing record, choose **New script tag**, enter the actual page title and URL, then paste the generated script into the page head.
3. Build your page and paste back its JSON-LD. Confirm the selected technique matches. Switch to a different technique and check that the result changes.

## What this checks

The comparison uses exact strings in the direct `about` → `@id` path. It reads a single field fragment, a plain object with the standard HTTP or HTTPS Schema.org context, or a single JSON-LD script with only the type attribute. Multiple topics in an array are supported. A matching field alone cannot establish that the surrounding page has a valid context or even contains the field after publishing.

Keep keys unique. The tool uses the browser's JSON parser, which keeps the last occurrence of a repeated key. It does not expand linked data, process aliases, inspect nested graphs or load remote contexts. For a general graph use a JSON-LD processor. The technique identifier describes the subject of the page. It does not establish safety, efficacy or search placement.

## Check the distinction on real pages

The audiojs maintainer [merged these identifiers](https://github.com/audiojs/web-audio-api/pull/106). The buttons use the two published topic values, checked on 31 December 2026. Compare the [source at the merge](https://github.com/audiojs/web-audio-api/blob/087db653e48f2b632a58237cd39fd8dca8262fea/examples/catalog.js#L94-L114) with the JSON-LD in the pages.

| Example | SSTIM 0.22.0 record | Distinction |
|---|---|---|
| [Binaural beats](https://audiojs.dev/web-audio-api/examples/binaural-beats/) | [Binaural Beat Stimulation](https://w3id.org/sstim/vocab#techBinauralBeats) · [detail JSON](https://w3c-cg.github.io/sstim/api/v1/releases/0.22.0/terms/fe17a78671c178fea4891339f6c7cc161d9978786dbed20cea45c92078009431.json) | The tones go to separate ears. |
| [Beating](https://audiojs.dev/web-audio-api/examples/beating/) | [Monaural Beat Stimulation](https://w3id.org/sstim/vocab#techMonauralBeats) · [detail JSON](https://w3c-cg.github.io/sstim/api/v1/releases/0.22.0/terms/87d7f354c6a05c85e28b83d4cc2d6649a079841495b2e2b7366a242a613b0472.json) | The two tones mix in a single signal. |

[Try the cross-project query](https://w3c-cg.github.io/sstim/ecosystem/discovery/). Its immutable example data includes a proposed guide topic and 46 Web Audio examples. Adding a tag to your own page does not add it to that snapshot.

## Catch a lost or swapped topic during a build

Save the JSON-LD object your site generator actually produced in `record.jsonld`. Choose the identifier you expect independently of the generated file. From the repository root, run this check with Node.js.

```sh
node scripts/check-topic.cjs 'https://w3id.org/sstim/vocab#techBinauralBeats' < record.jsonld
```

Exit code 0 means the identifier was found, 1 means the input failed the check and 2 means the command needs a supported identifier and redirected input. Supply a single record, script or field. The command only reads standard input and the local topic definitions. You can copy `scripts/check-topic.cjs`, `docs/topics/topic.js` and `docs/topics/terms.js` together, preserving their paths and licenses.

## Reproduce the checks

From the repository root, run `node --test tests/topics.test.cjs` with Node.js 22 or 24. Tests cover each topic and page type, misleading labels, alternate identifiers, malformed input, unsupported contexts and HTML escaping. No dependencies are required.

The [released SSTIM index](https://w3c-cg.github.io/sstim/api/v1/releases/0.22.0/index.json) and term details supply the 39 non-deprecated concepts explicitly in `sstim-v:TechniqueScheme`. To regenerate the offline selection from a local SSTIM build, run `python3 scripts/topic_terms.py /path/to/sstim/dist/api/v1/releases/0.22.0` and compare `terms.js`. This step is unnecessary to use the page.

Technique labels and definitions by Renato Fabbri, [SSTIM 0.22.0](https://w3id.org/sstim/0.22.0), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The selection keeps English labels, definitions, IRIs and detail paths, sorted by label. The code follows the repository license. The project examples imply no affiliation or endorsement.
