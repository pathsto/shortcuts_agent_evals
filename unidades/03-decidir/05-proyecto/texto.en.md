---
original: 8930571df7b3
---
**What this is for.** You’ll bring everything together in a report. It should be enough for someone else to repeat the test, reach the same numbers and understand what went wrong.

**Fictional case.** The shop uses v1. The team proposes v2, which handles several orders, gives the tracking code and costs less.

## What the numbers show {ejemplo}

| What was measured | v1 | v2 |
|---|---:|---:|
| Trials passed | 87 of 120 | 100 of 120 |
| Trials with a critical failure | 0 | 18 |
| The shop ended up right, but the path was wrong | 3 | 13 |
| Successes on new tasks | 0 of 30 | 29 of 30 |

v2 passes more. It also does harm 18 times: it cancelled without clear permission, or said it had cancelled when it hadn’t.

## Before giving an opinion

Read one failed trial from each problem case. Write down which rule it broke, how the order ended up and whether the customer would notice. Ana, for example, would think it was cancelled until the parcel arrived.

==Someone else must be able to repeat the test and reach the same table.== Write down the versions, the cases, how many trials you ran and the seed, the number that fixes the randomness.

## Takeaway {llevarte}

Present the numbers, the trials that explain them and what’s needed to repeat them.
