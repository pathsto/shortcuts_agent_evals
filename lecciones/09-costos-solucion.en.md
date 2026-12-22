---
original: aef280eaee25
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

# Another practice: solution for the cataloging evaluation

## Definitions and calculations

**Cost per attempted task** divides all agent spending by all runs:

- Numerator: total agent cost, including successes, failures, and retries.
- Denominator: attempted tasks, including retries.

For A:

```text
USD 160 / 80 attempted tasks = USD 2.00 per attempted task
```

For B:

```text
USD 240 / 80 attempted tasks = USD 3.00 per attempted task
```

**Cost per success** divides that same full bill by the successes, rather than dividing only the spending attributable to successful tasks:

- Numerator: the same total agent cost.
- Denominator: number of successes.

For A:

```text
USD 160 / 40 successes = USD 4.00 per success
```

For B:

```text
USD 240 / 64 successes = USD 3.75 per success
```

All these results are exact to two decimal places; rounding does not change the comparisons.

Because the number of distinct photographs resolved is not reported, this cost per success is **per passing run, not per cataloged photograph**. These data cannot be used to calculate the cost per distinct photograph cataloged.

## Why the order changes

A is cheaper per task: 2.00 < 3.00 USD. However, it passes only 40 of 80 tasks:

```text
A’s success rate = 40 / 80 = 0.50 = 50%
B’s success rate = 64 / 80 = 0.80 = 80%
```

You can also check this using `cost per task / success rate`:

```text
A: USD 2.00 per task / 0.50 = USD 4.00 per success
B: USD 3.00 per task / 0.80 = USD 3.75 per success
```

B spends 1.5 times what A spends (`240 / 160 = 1.5`), but produces 1.6 times as many successes (`64 / 40 = 1.6`). Its bill is divided among proportionally more successes, which is why it comes out lower in USD per success.

## Manual review and recommendation

First calculate the failed tasks:

```text
A: 80 attempted tasks − 40 successes = 40 failed tasks
B: 80 attempted tasks − 64 successes = 16 failed tasks
```

Then calculate the cost of reviewing them. Every failed run incurs this charge, even if a later retry of the same photograph succeeds:

```text
A: 40 failed tasks × USD 5 per failed task = USD 200
B: 16 failed tasks × USD 5 per failed task = USD 80
```

Total spending to compare against the budget is:

```text
A: USD 160 for the agent + USD 200 for review = USD 360
B: USD 240 for the agent +  USD 80 for review = USD 320
```

A does not meet the budget because 360 > 330 USD. B meets it because 320 ≤ 330 USD. **I recommend B under the stated condition.** It is the only one of the two that fits the budget, so the lowest-total-cost tiebreaker is not needed.

As an additional check, full spending per success, now including reviews, would be:

```text
A: USD 360 / 40 successes = USD 9.00 per success
B: USD 320 / 64 successes = USD 5.00 per success
```

These last two quotients include manual review, so they are not the basic cost per success defined at the beginning of this solution.

## What data would change the decision

The cost of reviewing a failed task would change it. If that cost were **USD 2** instead of USD 5, with all other data unchanged:

```text
A: USD 160 + 40 × USD 2 = USD 240
B: USD 240 + 16 × USD 2 = USD 272
```

Both would meet the USD 330 budget, and A would have the lower total cost: 240 < 272 USD. In that case I would recommend A, even though B would still have the lower agent cost per success: 3.75 < 4.00 USD. This shows why that quotient does not decide automatically.

In general, if `r` is the review cost per failed task, A has lower total spending when:

```text
160 + 40r < 240 + 16r
24r < 80
r < 10/3 USD ≈ 3.33 USD
```

At `r = 10/3`, they tie. The budget must be checked separately: for example, if the review cost were too high, neither version might meet it.

## Tempting answers that fall short

- **Choosing A because 2.00 < 3.00 USD per task.** That comparison answers what it costs to run a task, not what it costs to obtain a passing run or to meet the budget. The 40 and 16 failures, and the USD 5 review charge per failure, are the data missing from that conclusion.
- **Choosing B solely because 3.75 < 4.00 USD per success.** The order is correct, but that reason is insufficient: the quotient still excludes manual review. With review at USD 2 per failure, B retains its advantage in agent cost per success, yet A meets the decision rule with lower total spending.
- **Dividing by successes in one calculation and by tasks in the other without keeping the same numerator.** Both metrics use the total bill. The denominator changes: 80 attempted tasks or each version’s number of successes.
- **Subtracting spending on failed tasks from the numerator.** The prompt says the bill already includes them. Removing it would measure something else and would no longer reproduce the costs of USD 160 and USD 240.
- **Charging only one review per photograph left unresolved.** The prompt charges every failed run, even if a later retry of the same photograph succeeds. That is why the charges are calculated from 40 and 16 failed runs. The number of distinct photographs left unresolved is not given and does not determine those charges.

## If there were no successes

With zero successes, the denominator of cost per success would be zero and the division would be undefined. Report total cost, attempted tasks, and `0 successes`, and write **“cost per success undefined.”** Do not report `USD 0 per success`: that would suggest that obtaining a success costs nothing, when in fact there were no successes among which to divide the bill. Cost per attempted task can still be calculated as long as there are attempted tasks.

## Self-assessment rubric

| Criterion | Achieved | Partial | Not yet |
|---|---|---|---|
| Cost per task | Calculates A = 2.00 and B = 3.00 USD per task, with the full bill, 80 runs, and explicit units. | Calculates one version correctly or does not explicitly state a unit or a component of the numerator. | Uses successes as the denominator or excludes failures or retries from the bill. |
| Cost per success | Calculates A = 4.00 and B = 3.75 USD per success, keeping the full bill and using 40 and 64 passing runs. | Gets one value or makes a copying error while retaining the definition. | Divides only successful spending, uses 80 as the denominator, or reports a value with no calculation. |
| Explanation of the order | Orders A before B per task and B before A per success; uses the 50% and 80% success rates, or the relationship of 1.5 for spending versus 1.6 for successes, to explain the difference. | Gets both orders or relates the counts to the quotients, but does not connect both parts. | Omits one of the orders or merely repeats which number is smaller. |
| Decision under the budget | Calculates 40 and 16 failed runs and applies the review charge to each one, even if a later retry succeeds; gets 200 and 80 USD for review and 360 and 320 USD in total, and recommends B because 320 ≤ 330 and A is over budget. | Recommends B with some of those calculations or without explicitly comparing both totals with USD 330. | Recommends solely from a quotient, ignores the review charge, or charges only one review per unresolved photograph. |
| Sensitivity of the recommendation | Proposes any valid change to a piece of data and shows, with a calculation, that it changes the recommendation. Compares both versions’ totals with the budget. It is also valid if neither version meets it and neither is recommended. The USD 240 and USD 272 totals and the `10/3` threshold are examples, not requirements. | Names relevant data and shows its effect, but the calculation is incomplete or does not check the budget. | Says the recommendation could change without identifying data or supporting it. |
| Zero-success case | Declares cost per success undefined and keeps spending, tasks, and zero successes in the report. | Recognizes that division is impossible but proposes an ambiguous report. | Reports zero USD per success or discards the spending. |
