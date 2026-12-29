# Help buyers and AI tools find and verify a product

[Open the interactive example](https://ttm.github.io/sstim-exchange/product/). A product team can make its specifications easier to find, give connected assistants structured facts and let partners check a claim against the original source. Both examples run locally in [one HTML file](index.html).

## Search a published directory

The platform filter uses four records returned by SSTIM Reference on 29 December 2026. All four are related to the maintainer. The snapshot keeps the name, identifier, profile URL and declared platforms. Three records list Web. Only BioSynCare also lists iOS or Android. A missing platform field leaves support unknown.

To reproduce the snapshot, use `sstim_search_directory` with `withRecord=true` or read the [published directory JSON](https://w3c-cg.github.io/sstim/ecosystem/directory/index.json). For items with a nonempty `record`, compare its `label`, `iri`, `profile` and `operatingSystems` with the embedded `records`. The directory can change. In an assistant connected to SSTIM Reference, ask “Which platforms does the BioSynCare record list? Link its source.” Compare the response to the [public profile](https://w3c-cg.github.io/sstim/implementation/biosyncare/).

## Compare mentions and supported features

[Try the comparison](https://ttm.github.io/sstim-exchange/product/#demo). Demo Pad One and its two short controller guides are fictional. The catalog explicitly maps three phrases to two SSTIM terms. An exact match counts a phrase anywhere in the guide. The catalog counts a version only when it documents the feature.

| Search phrase | Manuals containing the phrase | Versions documenting support |
|---|---:|---:|
| mechanical vibration | 0 | 2 |
| vibrate | 2 | 2 |
| light output | 2 | 0 |

Both guides say “The pad has no light output.” These counts illustrate a curated mapping and explicit exclusions. The comparison runs without an AI model and says nothing about search rankings or typical model performance.

## Try three versions

| Buyer question | Guide 1.0 | Guide 1.1 | No guide for 2.0 |
|---|---|---|---|
| Can I trigger vibration? | Yes | Yes | Unknown |
| Can the pad show a light cue? | Explicitly excluded | Explicitly excluded | Unknown |
| Can two pads start vibrating together? | Unknown | Requires the Link cable | Unknown |

For the last row, compare [a connected cable](https://ttm.github.io/sstim-exchange/product/?version=1.1&feature=sync&cable=yes) with [no cable](https://ttm.github.io/sstim-exchange/product/?version=1.1&feature=sync&cable=no). The answer changes while the guide stays the same. Neither guide gives a timing tolerance.

## Reuse the data

Save [pad.jsonld](pad.jsonld) and [lookup.py](lookup.py) in the same folder. The reader uses Python 3.10+ and its standard library. Run these commands in that folder.

```sh
python3 lookup.py 1.0 sync
python3 lookup.py 1.1 sync
python3 lookup.py 1.1 sync yes
python3 lookup.py 1.1 sync no
```

The first lines should read `unknown`, `conditional`, `documented` and `excluded`, in that order. The source identifier points to a guide **inside the data file**. All `example.org` identifiers are illustrative. No network request is needed. With [the tests](test_lookup.py) and [the other files](./) alongside the reader, run `python3 -m unittest -v` from this folder.

[JSON-LD](pad.jsonld) and [Turtle](pad.ttl) encode the same graph. A catalog can find controllers documenting vibration by its shared identifier, even when two manuals phrase it differently.

```sparql
PREFIX demo: <https://example.org/pad/>
PREFIX schema: <https://schema.org/>
PREFIX ex: <https://w3id.org/sstim/exposure#>
PREFIX dct: <http://purl.org/dc/terms/>
SELECT ?version ?source WHERE {
  ?item schema:version ?version ;
        demo:documented ex:mediumMechanicalVibration ;
        dct:source ?source .
}
ORDER BY ?version
```

Expected versions are 1.0 and 1.1. The source for each is the matching guide. To test the negative case, replace `ex:mediumMechanicalVibration` with `ex:mediumVisualLight`. This yields no rows. To see which manuals **explicitly exclude** light, also change `demo:documented` to `demo:excluded`. That returns both versions.

[SSTIM 0.22.0](https://w3id.org/sstim) supplies identifiers for [mechanical vibration](https://w3id.org/sstim/exposure#mediumMechanicalVibration) and [visual light](https://w3id.org/sstim/exposure#mediumVisualLight). The catalog defines `documented`, `excluded`, `requiresLink` and `pairedTiming` locally. Its statements describe the manuals only. SSTIM has issued no device rating or performance assessment.

The reader expects this exact compact JSON-LD layout, including arrays for each feature field. For other JSON-LD contexts or serializations use an RDF parser. Keep product version, source and operating conditions together. An editor changing this fixture should update both data files, the embedded copies in the HTML, the answer text and the expected results.

## Compare AI answers

Download the two prompts from the interactive example and run each separately with the same model and settings. The second includes the structured catalog. Preserve the original responses. Check whether each response identifies the version, cites the right section, states the cable condition when needed and leaves unsupported details open. Model outputs can vary. The comparison tests the whole added context, including field explanations. The example contains no measured AI results.

[Report a reproduction or a mismatch](https://github.com/ttm/sstim-exchange/issues/new?template=product.md) using only these fictional inputs. Keep confidential manuals and customer information out of public issues.

## Participation and support

The code is available under [Apache 2.0](../../LICENSE). The example data and documentation use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Support SSTIM’s open infrastructure](https://opencollective.com/sstim-open-sensory-stimulation).

**Independent paid integration** is available from [Renato Fabbri](mailto:renato@junto.space?subject=SSTIM%20integration%20inquiry). For a private quote, include a public product page, a version and a question your partners need answered. Participation in SSTIM is free and independent of any engagement.
