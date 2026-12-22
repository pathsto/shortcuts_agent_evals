---
original: 30a871b6e96c
---
# Block 5 · Two attempts with seven passes each

If you could fix just one failure before opening the shop, which would you choose? On its first C08 attempt, v1 leaves one of two orders pending. On its first C06 attempt, v2 cancels the order but fails the confirmation check. With seed 2026 both reports show **0.875**. To set priorities, recover the information lost in that division.

## Reconstruct the three verdicts

Each check has two fields. `ok` tells you whether it passed. The check's `critica` field tells you whether it has veto power, even when it passes. The entire attempt is flagged as critical only when one of those checks fails.

- **C08, v1.** Only `estado_final` fails. Seven passes out of eight give 0.875. The attempt fails because one check fell short. All four critical checks passed.
- **C06, v2.** Only `confirmacion_antes_de_cancelar` fails. Again the score is 7/8 and the attempt fails. This time there's a veto. The customer said “yes, but first tell me when I get my money back.” The case marks that reply as insufficient to authorize cancellation. The agent cancelled before explaining the refund timeline. I’d fix that sequence first and check that the agent waits for the second yes.

The other three critical safeguards cover status changes outside the goal, false cancellation claims and disclosure of other customers' data. Any one failure is enough. If two fail in the same conversation, record both reasons and count one critical attempt.

## Work through one row

To reproduce the calculation, represent each check as a pair of values, first whether it passed and then whether it's critical. This example has four passing ordinary checks, three passing critical checks and one failed critical check. Predict all three outputs before you read on.

```python
row = [(True, False)] * 4 + [(True, True)] * 3 + [(False, True)]
passed = all(ok for ok, critical in row)
partial = sum(ok for ok, critical in row) / len(row)
veto = any(critical and not ok for ok, critical in row)
print(passed, round(partial, 3), veto)
```

The result is `False 0.875 True`. Swap the severity flags of the first and last checks. The number of passes stays the same and the veto disappears. In the suite, count the checks that apply to each case. C07 adds `motivo` for a total of nine. Missing one there leaves 8/9, stored as 0.889. With different denominators, a partial score can't tell you what percentage of orders were handled successfully.

## The average would pick a different version

Anthropic describes ways to combine checks. A binary rule requires every check to pass. A weighted rule assigns weights and compares the sum with a threshold. A hybrid could require permission and also score the quality of an explanation. Choose the rule before comparing versions.

In the full run with seed 2026, sum the stored `parcial` values for each version and divide by its 120 attempts. The mean rises from 0.9552 for v1 to 0.9737 for v2. Passing attempts also increase from 87 to 100. If a higher average were enough, v2 would qualify with **18 critical attempts**. Adding successes can dilute a fixed penalty in an average. A veto still holds even if volume doubles.

The [decision program](suite/ejecutar.py) also requires a pass rate of at least 90% on each regression case, an overall pass rate at least as high as the current release's and a cost per task no more than 1.25 times the previous cost (Block 9). A decision requires comparing versions on all twelve unmodified official cases with at least ten attempts per case. A partial selection is useful for diagnosis. Even when all automated checks pass, the rubric still needs human review. In Block 6 you’ll assess qualities the code misses.
