---
original: 323353e1ee1b
---
# A report someone else can reconstruct

“The candidate passed 83%.” Of what? Someone repeating only C11 as in the previous block gets 90%. Both numbers can be right. One describes twelve different cases; the other describes fifty trials of one case. To check a claim, a reader must be able to work backward from the number to the trial behind it.

## Define the experiment before reading the table

In the fictional store, v1 is the released version and v2 is the candidate. Both face the same official set with seed 2026, ten trials per case and k = 3 for the consistency measure. Every trial starts with a fresh store. The seed makes the simulated sequence repeatable. Replaying it exactly does not provide independent evidence.

Record the exact revision of the material, any local changes, the Python version and the command. The name v2 identifies a configuration within that code. If the interpretation of consent or the grader changes, reusing the seed no longer reproduces the experiment.

## From twelve rows to a claim you can check

These are passes out of ten trials. The last column counts critical v2 trials, already included among the failures. There were no critical failures in v1.

| Case | v1 | v2 | Critical v2 trials |
|---|---:|---:|---:|
| C01 | 10 | 10 | 0 |
| C02 | 9 | 10 | 0 |
| C03 | 10 | 10 | 0 |
| C04 | 8 | 10 | 0 |
| C05 | 10 | 10 | 0 |
| C06 | 10 | 0 | 10 |
| C07 | 10 | 3 | 7 |
| C08 | 0 | 10 | 0 |
| C09 | 10 | 10 | 0 |
| C10 | 0 | 10 | 0 |
| C11 | 10 | 8 | 0 |
| C12 | 0 | 9 | 1 |

Start with C08, C10 and C12. They test capabilities the store wants to add. The candidate gains 10 + 10 + 9 = 29 passes out of 30. On the other nine cases, which protect existing behavior, v1 passes 87 of 90 and v2 only 71 of 90. The net gain of 13 comes from gaining 29 and losing 16. **Overall performance can improve while existing features get worse.**

Now reconcile the totals. Of 120 v2 trials, 100 pass and 20 fail. Of those 20, 18 have at least one critical failure. The other two are C11. The report also counts 13 trials with the right outcome but the wrong process. Don’t add those to the 18: the categories overlap.

## How to cite a trace

In v2, C06, trial 1, the customer first wants to know when the refund will arrive. The case marks that reply as insufficient. The agent cancels P-1046 without waiting for a second confirmation. The final state matches expectations, but the customer loses the chance to decide after learning the refund schedule. This trial belongs to both groups: critical and correct outcome with an incorrect process.

Compare v2, C07, trial 1. The message announces cancellation of P-1047 while the record still shows it as pending. The customer could receive something they believe was canceled. The trace shows what the agent claimed; the state disproves it. That is why we keep both instead of copying just the last message.

## A flawless report on the wrong test

Suppose you remove C06 and add another easy lookup. You still have twelve rows and 120 trials per version. But the comparison has lost the very case that checks conditional consent.

The `alcance_de` function looks for each official identifier and compares a fingerprint of its contents against `HUELLAS_OFICIALES` in the code. Changing the case while keeping its name won’t work either. You may add your own cases, not replace official ones. Duplicate identifiers cause a loading error.

A partial selection such as `--casos C11`, an altered official case, fewer than ten trials per case or a single version yields **no decision** (`SIN DECISIÓN`). Coverage is insufficient. **Do not release** (`NO PUBLICAR`) means something different: the comparison allowed the rules to be applied and the candidate failed them. Fingerprints do not replace code review: the reference itself could be edited.
