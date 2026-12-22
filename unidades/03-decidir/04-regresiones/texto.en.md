---
original: 83bcd4c3ea4e
---
On C11, v1 passes 10 of 10 trials and v2 passes 8 of 10. Did v2 get worse, or was it bad luck?

## The numbers alone {ejemplo}

The intervals run from 72% to 100% for v1 and from 49% to 94% for v2. Their overlap neither proves equality nor rules out a difference: you have to test the difference itself. Fisher’s exact test gives p ≈ 0.47: with ten trials there’s no evidence that v2 got worse.

On C06 there’s no doubt: 10 of 10 against 0 of 10. Nor on C07: 10 of 10 against 3 of 10, with seven critical failures.

## The trace decides

Both C11 failures are the same: v2 cancelled without looking up the order. That isn’t new: v1 skips it too, on C02 and C04. Over 50 trials of C11, v1 passes 48 and v2 passes 45. ==A small drop is confirmed by comparing the kind of failure in both versions==, not by adding decimal places.

What’s new turns up in those 50 trials: on trial 19, v2 cancelled without asking. On its own that proves nothing, but v1 never cancelled without a clear yes. With 10 trials, v2 already did it two ways: without asking (C06 trial 7, C12 trial 8) or by taking a “yes, but…” as a yes (the other nine C06 trials).

## Takeaway {llevarte}

When a score drops, check the interval and read the failed traces before deciding whether it’s a regression.
