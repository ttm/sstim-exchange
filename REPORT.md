# Preserving target identity across phase conventions

**Reproducible technical note · 29 December 2026**

## Question

Can two proposed adapters recover the configured frequencies and starting phases of sinusoidal visual targets when the event list reverses their order?

## Method

The [input](targets.xml) contains two synthetic targets, with different rates and signs of phase. The [exporter](export_sstim.py) converts each angle θ to (θ mod 360) / 360 cycles and assigns a label based on the source row and name. The [reader](ssvep_targets.py) recovers each value in requested label order and converts cycles to units of π. The [test](exchange.py) validates both sides against SSTIM Full 0.22.0, compares the graph to a saved fixture and checks each numeric array. Use the [instructions and versions](README.md) to repeat it.

## Observations

In reverse order both pairs agreed with the expected values, 8.2 Hz with 1.75π and 12.6 Hz with 0.5π. The separate [20-target demonstration](ssvep_targets.py) checks a within-adapter round trip. The automated [checks](test_exchange.py) cover duplicate event labels and unsupported XML waveforms, dataset integrity, quoted input evidence and the review workflows.

## Scope of the result

This is a small positive interoperability test by the author of the proposed adapters. Both adapters share the same validation client. There is no independent implementation check. Reordering source rows would change these row-based identifiers. The minimal XML does not describe geometry. Neither program ran a display or measured timing. The result says nothing about phase at the retina, EEG discrimination, or equivalent experiments.

A useful independent replication would freeze the XML and expected array values, have another group implement a reader without the example code, and report mismatches for repeated names, phase wraparound, unsupported shapes and target order. Publish negative cases alongside successful comparisons, with software revisions and permission for attribution.
