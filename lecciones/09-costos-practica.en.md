---
original: ea4fc95ced38
---
# Guided practice: move the limit on paper

A variant of v2.1 reads 1,200 instruction tokens at each step. A million input tokens cost $3. If an attempt takes five steps instead of two, how much extra does it cost just to reread those instructions?

The variant passes all 120 attempts and meets the other rules. It costs $0.01460 per task. Version v1 costs $0.00959 per task and $0.01323 per success. Divide the variant’s cost per task by v1’s. Does it meet the official cap of 1.25? What about a hypothetical cap of 1.55? Equality is allowed. Compare before rounding. The printed prices are rounded but precise enough to distinguish these limits. Finally, try a hypothetical cap of 1.25 on cost per success.

## On your own: routing returns

Two fictional versions process the same 200 requests. A, the current version, spends $16, passes 120 and consumes 360 seconds in total. B spends $20, passes 180 and consumes 450 seconds. Neither has critical failures. The budget allows up to 1.25 times A’s cost per task and requires at most 2.6 seconds of work per success.

Tabulate cost and time per task and per success. Recommend a version under those two limits. Can you promise that 95% of requests will finish in 2.6 seconds or less? Defend your answer.

# Another practice: evaluating a cataloging agent

A library cooperative is evaluating two versions of an agent that catalogs historical photographs. A task is one run on a photograph. A task is a success if that run produces a record that passes validation for date, authorship, and location.

All data is fictional. Versions A and B in this practice are not the ones from the returns exercise. The solutions to both practices open together; this one comes last.

## Run data

The two versions received the same photographs. The figures include every retry: each retry adds one attempted task, and its spending is already included in the total cost. Therefore, 80 counts runs, not distinct photographs. Total cost includes both successful and failed runs.

| Version | Attempted tasks | Successes | Total agent cost (USD) |
|---|---:|---:|---:|
| A | 80 | 40 | 160 |
| B | 80 | 64 | 240 |

Each failed run requires a manual review that costs **USD 5**, even if a later retry of the same photograph succeeds. That charge is not included in the table’s total agent cost.

For each version’s batch of 80 attempted tasks, with these same figures, the budget allows total spending of up to **USD 330**, including the agent and manual reviews. Of the versions that meet the budget, the cooperative chooses the one with the lowest total cost.

## Questions

1. Calculate the cost per attempted task and the cost per success for each version. Show the numerator, denominator, and units for every calculation.
2. Order the versions from lowest to highest by each cost. Compare the two orders and explain how they relate to the success counts or rates.
3. Calculate total spending for each version, including manual reviews, and recommend a version under the stated budget condition. Support the recommendation with your calculations.
4. Identify a specific piece of data that would change your recommendation and show with a calculation how it would change.
5. Explain how you would report cost per success if a version had zero successes.

Express unit costs (per task or per success) in USD with two decimal places; totals may be given in whole USD when they are exact. Keep exact values during the calculations and round only the final result; if you need an approximate intermediate value, use at least four decimal places.
