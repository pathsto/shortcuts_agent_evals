---
original: 5902165ecbba
---
# Guided practice: move the limit on paper

A variant of v2.1 reads 1,200 instruction tokens at each step. A million input tokens cost $3. If an attempt takes five steps instead of two, how much extra does it cost just to reread those instructions?

The variant passes all 120 attempts and meets the other rules. It costs $0.01460 per task. Version v1 costs $0.00959 per task and $0.01323 per success. Divide the variant’s cost per task by v1’s. Does it meet the official cap of 1.25? What about a hypothetical cap of 1.55? Equality is allowed. Compare before rounding. The printed prices are rounded but precise enough to distinguish these limits. Finally, try a hypothetical cap of 1.25 on cost per success.

## On your own: routing returns

Two fictional versions process the same 200 requests. A, the current version, spends $16, passes 120 and consumes 360 seconds in total. B spends $20, passes 180 and consumes 450 seconds. Neither has critical failures. The budget allows up to 1.25 times A’s cost per task and requires at most 2.6 seconds of work per success.

Tabulate cost and time per task and per success. Recommend a version under those two limits. Can you promise that 95% of requests will finish in 2.6 seconds or less? Defend your answer.
