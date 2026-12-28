---
original: f4e6a3714769
---
# Three trials · Count each one once

| Trial | Score | Does it pass? | Veto? |
|---|---:|---|---|
| A | 8/8 = 1 | Yes | No |
| B | 7/8 = 0.875 | No | No |
| C | 6/8 = 0.750 | No | Yes |

The average is (1 + 0.875 + 0.750) / 3 = 0.875. One out of three passes. C fails two critical checks, but it’s a single critical trial.

If you fix the false claim, C goes up to 7/8 and the average to 2.75/3 ≈ 0.917. But it still shows another person’s details. There’s still one pass and one critical trial. Three trials help you find the harm, not decide on a release.

**If your answer was “it improved, so we can release it”:** the number went up, but the veto is still there.

## Library · Look case by case

**First decision: do not release.** The total improves: from 108/120 = 90% to 114/120 = 95%. The cost, 1.20, doesn’t go over 1.25. There are no critical failures. But one regression case passes 8/10 = 80%, and the minimum is 90%. If you pooled the two cases they’d give 18/20 = 90% and you wouldn’t see the problem.

**Second decision: release**, unless a person’s review finds something else. With 9/10 on both cases, each reaches the minimum and the other rules are still met.

**After the discovery: do not release.** There’s now one critical trial, and the maximum is zero. There are still 114 passes, because that trial was already among the six that failed.
