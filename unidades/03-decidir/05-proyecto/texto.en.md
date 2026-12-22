---
original: 43eb89adf447
---
**Fictional case.** The shop is running v1. The team proposes v2: it handles several orders, gives the tracking code and costs less. Your job is to run the suite and present the evidence.

## What the suite shows {ejemplo}

| Measure | v1 | v2 |
|---|---:|---:|
| Passed | 87/120 | 100/120 |
| Critical failures | 0 | 18 |
| Right outcome, wrong trajectory | 3 | 13 |
| Capability (C08, C10 and C12) | 0/30 | 29/30 |

v2 improves where expected. The critical failures cluster in C06 (10), C07 (7) and C12 (1).

## Before giving an opinion

Read one failed trace from each case. For each one, note which rule it broke, whether the final state was right and whether the customer would notice. ==The report has to let someone else repeat the run and get the same table==: record the version, seed, number of trials and cases.

## Takeaway {llevarte}

Present the table, the traces that explain it and whatever someone needs to repeat it.
