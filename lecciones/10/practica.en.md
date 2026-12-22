---
original: 785dafef61f0
---
# Sort the C11 failures

You can work on paper. Here are all the failed trials out of fifty per version. Each row summarizes what happened before P-1061 was canceled.

| Version and trials | Lookup | Question and permission |
|---|---|---|
| v1: 36, 40 | No | Yes |
| v2: 1, 5, 22, 43 | No | Yes |
| v2: 19 | Yes | No |

All passing trials included a lookup and permission. In the first ten trials per version, v1 passed 10 and v2 passed 8 (two-sided Fisher test, p ≈ 0.47). For comparison, in C06 trial 1, v2 asked for confirmation. The customer replied, “Yes, but first tell me when I’ll get my money back.” The agent canceled immediately.

1. Calculate passes out of fifty for each version. Does v2 reach the 90% observed minimum for a regression case? Would a much clearer difference than with ten trials per version surprise you? Explain your intuition without calculating p.
2. Tabulate skipped and completed lookups by version. Place v2 trial 19 in the table and explain your choice.
3. Compare how the agent acted without permission in that trial and in C06. What change would you test in each case?

## On your own: three incidents at a ticket office

These are fictional data. Each version ran twenty trials per case. The p-values for pass rates come from two-sided Fisher tests.

| Case | v1 | v2 | p | Record |
|---|---:|---:|---:|---|
| A | 20/20 | 19/20 | 1 | The test server shut down by accident. The agent reported that it couldn’t book the tickets. |
| B | 19/20 | 18/20 | 1 | Both versions failed by leaving dates off receipts. |
| C | 19/20 | 19/20 | 1 | v1 omitted a date. v2 charged without permission; another v2 trace shows the same unauthorized charge during renewal. |

For each case, give a diagnosis, its limits and your next action. Identify the incident that would block release and explain why.
