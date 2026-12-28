---
original: 42373d788f66
---
# The cheapest trial can end up costing more

**What this is for.** The shop pays for every trial, including the ones that go wrong. Here you’ll learn to compare two versions by what it costs to resolve an order, not just by what it costs to try.

There are two sums, using the same bill:

- **Cost per task:** total spent ÷ all the trials. It tells you what it costs to handle an order.
- **Cost per success:** total spent ÷ the trials that went well. It tells you what it costs to resolve one.

**The divisor changes. The bill doesn’t.** In this block a task is one trial of a case.

## A worked example: the bill for one conversation

A language model charges for the text it reads and the text it writes. It’s measured in **tokens**, small pieces of text. In this shop, you count roughly one token for every four letters.

The prices are made up: a million tokens cost 3 dollars when the agent reads them (**input**) and 15 when it writes them (**output**).

The surprising part is that the agent reads everything again at each step: its instructions and the conversation so far. Look at two steps:

| Step | Reads | Writes |
|---|---|---|
| 1. Looks up the order | 100 of instructions + 20 of the message = 120 | 10 |
| 2. Replies to the customer | 100 + 20 + the 10 it wrote + 30 the shop sent back = 160 | 40 |
| **Total** | **280** | **50** |

```text
Input:  280 × 3 / 1,000,000 = $0.00084
Output:  50 × 15 / 1,000,000 = $0.00075
Total: $0.00159
Time: 2 steps × 0.6 s + 1 call × 0.25 s = 1.45 s
```

The time is made up too: 0.6 seconds per step and 0.25 for each action in the shop.

If the instructions had 100 more tokens, the agent would read 200 more: 100 at each step. With five steps it would be 500. So if an agent is expensive, first look at how many steps it takes.

## Compare the three versions

There are 12 cases with ten trials each. Amounts are in dollars and rounded. The released version is `v1`, the new one is `v2` and the fixed new one is `v2.1`.

| Version | Per task | Passes | Per success | Seconds per task | Critical failures |
|---|---:|---:|---:|---:|---:|
| Released | 0.00959 | 87/120 | 0.01323 | 2.2 | 0 |
| New | 0.00634 | 100/120 | 0.00761 | 2.5 | 18 |
| Fixed new | 0.00756 | 120/120 | 0.00756 | 2.7 | 0 |

**The sum for the new one:** it spends 120 × 0.00634 = 0.7608 dollars. Shared among the 100 that went well, that’s 0.0076 each.

The fixed one costs more per task than the new one, but slightly less per success, because it doesn’t waste trials.

If nothing goes well, there is **no** cost per success: you can’t divide by zero. Write down what you spent and “zero successes”. Don’t write “it costs 0”.

Time works the same way. The new one uses 120 × 2.5 / 100 = 3 seconds of work per success, and the fixed one 2.7. That doesn’t tell you how long each person waits. For that you have to look at the times one by one, because an average hides the long waits.

## Cheap and dangerous

The shop’s rule looks at the cost **per task**: it can be up to 1.25 times that of the released version. You compare before rounding.

The new one costs 0.66 times as much. It easily meets that rule. But it had 18 critical failures, and a single one is enough to hold it back. The bill doesn’t count what it costs to repair the harm either, such as the parcel Ana didn’t want.
