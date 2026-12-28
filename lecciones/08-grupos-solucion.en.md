---
original: a3fd3e45c5c2
---
# What stays hidden when one is enough

## Cancelling for the right reason

1. With two failures you can’t make a group of three failures. There’s always at least one good trial, so **pass@3 = 1**.
2. All-good groups: 8 × 7 × 6 / 6 = 56. **pass^3 = 56/120, about 47%.**
3. The other 64 mix good and bad trials. They count as a success for pass@3 and not for pass^3.

The 100% and the 47% come from the same ten trials.

## Two products

Six trials give 15 groups of four. Choosing four is the same as choosing the two left out: 6 × 5 / 2 = 15.

| Product | Measure | Why | Result |
|---|---|---|---:|
| Fixes for a program | pass@4 | The tests throw out the bad ones | 1 |
| Questions from people | pass^4 | Each reply reaches someone | 5/15, one third |

The first had a single failure, which can’t fill four places. For the second, only the groups that leave that failure out count: there are five.

**Minimum number of trials:** four different ones, because k is 4. With four there’s a single group, very little evidence.

**If the tests accept a bad fix**, having a good one doesn’t guarantee they’ll pick it. You’d also have to check the one they picked, in some other way.
