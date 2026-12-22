---
original: eac728f9a1ad
---
# A tie that disappears with repetition

In the simulated store, seed 2026 gives both v1 and v2 nine passes out of twelve with one attempt per case. Are the versions interchangeable? v2 already has two critical failures. The tie counts passes, not harm.

| Attempts per case | v1 passes | v2 passes | v2 critical failures |
|---|---:|---:|---:|
| 1 | 9/12 | 9/12 | 2 |
| 10 | 87/120 | 100/120 | 18 |

With more attempts, v2 leads on passes. Break down its 18 critical failures: 10 on C06, 7 on C07 and 1 on C12. The first row flags a risk. The second distinguishes a problem seen every time from one seen only once. Don’t add the rows: with the same seed, the first attempt is already included in the second row.

## What needs to reset

If one test cancels an order and the next inherits the store, the second no longer tests whether the agent can cancel a pending order. Resetting the store but replaying the same random sequence can still give you ten copies of one observation.

Each attempt therefore starts with a fresh store built from the initial state. Each simulation combines the overall seed, version, case and attempt number to produce its own seed. Rerunning the same set checks reproducibility; it doesn’t enlarge the sample. In a real store you’d also need to account for shared dependencies, such as an outage affecting every attempt.

## What ten passes tell you

For a case with independent attempts and a stable success probability, the 95% Wilson interval for ten passes out of ten runs from about 72% to 100%. With no failures, the lower bound simplifies to n / (n + 1.96²). For ten attempts that’s 10 / 13.84. You haven’t ruled out a rate well below 100%.

The 95% describes the method’s approximate coverage over repeated samples, not the probability that the rate lies in this particular interval. Nor does it correct poor case selection. With v1, C01 passes 10/10 and C08 passes 0/10. Pool them as twenty attempts at the same task and you get 50%, a poor description of either task.

The suite requires at least ten attempts per case to decide between versions with all twelve official cases intact in the selected set. That’s a release rule, not a guarantee of precision. The store requires zero critical failures for release.
