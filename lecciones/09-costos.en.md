---
original: 4e1ac0c7544b
---
# The cheapest attempt need not solve the most problems per dollar

The store pays for every attempt, even one that cancels the wrong order. Divide the bill by all attempts to see what it costs to handle a request. Divide it by passes alone to see how much you spent for each task that passed evaluation. **The denominator changes. The bill doesn’t.**

## Reconstruct the bill

In this simulation, a task is one attempt at a case. The agent rereads its instructions and history at each step, whether it sends a message or calls a tool. Prices and timing are fictional. A million units of text cost $3 for input or $15 for output. The suite estimates roughly one unit, or token, per four characters.

Imagine two steps with 100 tokens of instructions. The initial history contains 20 tokens. The agent issues a 10-token call, the tool returns 30 tokens and the agent replies with 40. The first step reads 120 tokens; the second reads 100 + 20 + 10 + 30 = 160. The call counts as output when issued and as input when read again.

```text
Input:  280 × 3 / 1,000,000 = $0.00084
Output:  50 × 15 / 1,000,000 = $0.00075
Total: $0.00159
Time: 2 steps × 0.6 s + 1 call × 0.25 s = 1.45 s
```

Adding 100 fixed instruction tokens adds 200 input tokens across those two steps. If the agent needed five steps, it would add 500. Check the trace before blaming the bill on the length of the final answer alone.

## Compare the same workload

Reference report, seed 2026. Costs are in US dollars and averages are rounded.

| Version | Per task | Passes | Per success | Seconds per task | Critical failures |
|---|---:|---:|---:|---:|---:|
| v1 | 0.00959 | 87/120 | 0.01323 | 2.2 | 0 |
| v2 | 0.00634 | 100/120 | 0.00761 | 2.5 | 18 |
| v2.1 | 0.00756 | 120/120 | 0.00756 | 2.7 | 0 |

v2 spends about 120 × $0.00634 = $0.7608. Spread that over 100 passes and you get $0.007608 per success. v2.1 costs more per attempt but slightly less per success. With zero passes, cost per success is undefined. Report the bill and the zero passes, not a zero price.

You can allocate total time too. For v2 that’s about 120 × 2.5 / 100 = 3 seconds of work per success, versus 2.7 for v2.1. This doesn’t mean each customer waits three seconds. Average time per task includes failures and hides long waits. You need individual durations to examine those.

## A bargain worth rejecting

The release rule compares **cost per task** against v1: the ratio must be less than or equal to 1.25 before rounding. v2 clears that limit at about 0.66. But its 18 critical failures alone disqualify it. The bill doesn’t even include fixing the damage. Even if repairs were free, the safety rule would still apply.
