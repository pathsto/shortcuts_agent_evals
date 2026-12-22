---
original: b2616d8013ce
---
v2 spends less per task than v1. Does that make it cheaper?

**Fictional prices.** The suite counts approximate tokens and applies made-up prices so you can practise the calculation: 3 dollars per million input tokens and 15 per million output tokens.

## Per task and per success {ejemplo}

| Version | USD per task | Passed | USD per success |
|---|---:|---:|---:|
| v1 | 0.00959 | 87/120 | 0.01323 |
| v2 | 0.00634 | 100/120 | 0.00761 |
| v2.1 | 0.00756 | 120/120 | 0.00756 |

Cost per success divides total spending by the number of passing trials. It penalises a cheap version that fails a lot.

## Where the cost comes from

Every step the agent takes rereads the instructions and the conversation so far. That’s why v1, with longer instructions and padded messages, costs more even when it does the same thing. ==The cost of a failed trial includes the cost of putting it right==, and an order cancelled without permission doesn’t show up in this table.

## Takeaway {llevarte}

Measure cost and time per success, not per trial. Set a cap relative to the released version in advance.
