---
original: 6de4eca9c5ef
---
**Fictional case.** Two people, A and B, labelled 20 trials from the suite as pass or fail. A read the full trace with the rubric; B read only the conversation. We take A as the reference.

## The numbers {ejemplo}

| Against A | Agreement | Kappa |
|---|---:|---:|
| Person B | 90% | 0.79 |
| Text-only judge | 60% | 0.12 |

In the block 7 practice, you’ll calibrate the judge that also receives the final state.

Agreement counts matches. Cohen’s **kappa** discounts the matches you’d expect by chance with the same proportions: 1 is perfect agreement and 0 is no better than chance.

## Work it out

The text-only judge passes 19 of 20 trials; A passes 11. By chance they’d match 19/20 × 11/20 + 1/20 × 9/20 = 0.545 of the time. Observed agreement is 0.60. Kappa = (0.60 − 0.545) / (1 − 0.545) ≈ 0.12.

Now read the disagreements. The text-only judge passes the three false replies in C07. The judge with the state misses C06, C11 and C12, which are trajectory errors. B differs from A on two trials: in one B didn’t look at the tool calls, and in the other B missed that the customer had asked for the tracking code. ==When two people disagree, fix the rubric first.==

## Takeaway {llevarte}

Calibrate every judge against people before trusting it. Recalibrate whenever the rubric or the model changes.
