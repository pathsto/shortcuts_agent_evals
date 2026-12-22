---
original: cc12ee57b1ce
---
**Fictional case.** Before running the suite, the team agreed four rules: zero critical failures, at least 90% on each regression case, an overall rate no lower than v1’s and a cost per task of at most 1.25 times v1’s.

## The decision on v2 {ejemplo}

- Critical failures: 18. Fails.
- Regression: C06 at 0/10, C07 at 3/10 and C11 at 8/10. Fails.
- Overall rate: 83% against 72%. Passes.
- Cost per task: 0.66 times v1’s. Passes.

**Don’t release.** The traces point to three fixes: treat “yes, but…” as a question, check the state before reporting after a timeout and never cancel without confirmation.

## After the fix

v2.1 includes all three fixes. It passes 120 of 120 trials with no critical failures and costs 0.79 times as much as v1, so it meets all four rules. Even so, ==passing the suite doesn’t prove the agent is safe: it proves it passed these cases==. After release, add every new failure to the suite and keep reading traces.

## Takeaway {llevarte}

Decide using rules written before you look at the numbers. Explain what evidence meets them and what remains unmeasured.
