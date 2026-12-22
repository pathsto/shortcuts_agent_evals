---
original: 282beb825be9
---
# The unit determines the limit

The extra steps add 1,200 × (5 − 2) = 3,600 input tokens. Rereading instructions costs an extra 3,600 × 3 / 1,000,000 = $0.0108 for that attempt. This is a hypothetical change to one attempt. Use the supplied averages to compare versions.

0.01460 / 0.00959 ≈ 1.52. The variant fails at 1.25 and passes at 1.55. Equality is allowed; compare before rounding. Since every attempt passes, each success costs $0.01460. Relative to v1’s $0.01323 per success, the ratio falls to 1.10 and would meet the alternative cap of 1.25. The question changed: one rule controls spending per request received, the other per request resolved. Choose before seeing results.

## The returns bill

| Version | USD per task | USD per success | s per task | s per success |
|---|---:|---:|---:|---:|
| A | 0.08 | 0.1333 | 1.80 | 3.00 |
| B | 0.10 | 0.1111 | 2.25 | 2.50 |

For B, divide 20 and 450 by 200 for the per-task columns and by 180 for the per-success columns. A looks cheaper per task but spreads spending over only 120 passes. B hits the cost cap exactly (0.10 / 0.08 = 1.25) and stays below the time limit per success. A exceeds the time limit. I’d recommend B under these criteria.

I wouldn’t promise that deadline. If 180 requests took 2 seconds and 20 took 4.5, they’d total exactly 450 seconds and only 90% would finish on time. If all took 2.25 seconds, all 200 would finish on time with the same total. Count the individual durations that meet the deadline.
