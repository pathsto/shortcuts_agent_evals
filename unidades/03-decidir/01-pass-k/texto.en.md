---
original: d0873934d481
---
**What this is for.** The same agent can handle an order well today and badly tomorrow. So each case is repeated several times. Each repetition is a **trial**. Now you need to sum them up in a number that doesn’t mislead.

## Ana’s order, ten times {ejemplo}

The timeout case, where the shop doesn’t answer in time, is repeated ten times. The new version gets 3 right and 7 wrong. If you pick any three of those ten trials:

- **Did at least one go well?** True for 71% of the groups of three. This is written **pass@3**.
- **Did all three go well?** True for less than 1%. This is written **pass^3**.

Same trials, two very different numbers. The sums are done step by step further down.

## Which one to use

**pass@k** fits when someone tries several answers and keeps a good one, as with several drafts of a program. The k is how many trials you look at.

**pass^k** fits when each trial belongs to a different person. It doesn’t help Ana that another customer was served well. ==For customer service, look at pass^k: it has to go well every time.==

## Takeaway {llevarte}

Before choosing the number, ask who suffers when a trial goes wrong.
