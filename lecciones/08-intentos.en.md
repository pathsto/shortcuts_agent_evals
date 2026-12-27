---
original: 4de61df6f603
---
# A tie that changes when you repeat

**What this is for.** Testing each case just once can make two versions look the same. Here you’ll see what changes when you repeat, and what you still don’t know after ten trials.

## A worked example: once versus ten times

The 12 cases were tested with the released version of the agent (`v1`) and the new one (`v2`).

| Trials per case | Passes, released | Passes, new | Critical failures, new |
|---|---:|---:|---:|
| 1 | 9/12 | 9/12 | 2 |
| 10 | 87/120 | 100/120 | 18 |

With one trial per case they tie on passes. But the new one already has two critical failures: the tie counts passes, not harm.

With ten, the new one passes more, and you can also see where its 18 critical failures come from:

| Case | Critical failures | In the files |
|---|---:|---|
| The “yes, but first…” | 10 out of 10 | `C06` |
| Ana’s timeout | 7 out of 10 | `C07` |
| “Cancel all my orders” | 1 out of 10 | `C12` |

One problem always appears and another appears once. With a single trial you couldn’t tell them apart.

Don’t add up the two rows of the first table: the first trial is already among the ten.

## Every trial starts from scratch

If one trial cancels Ana’s running shoes and the next uses the same shop, there’s nothing left to cancel. That’s why each trial creates a new shop.

The randomness has to change too. The simulation uses a **seed**, a number that decides what comes out at random. If you repeat the same seed, you get the same trial again. Ten copies of one trial are worth one.

In this shop each trial combines the overall seed with the version, the case and the trial number. Running everything again with the same seed lets you check the result, not collect more data. Some programs, such as Inspect, call these repeats *epochs*.

## What ten out of ten means

It doesn’t mean the agent always gets it right. An agent that gets 8 out of 10 right can also have a streak of ten.

There’s a sum that gives a reasonable range for the true rate: the **Wilson interval**. With 10 out of 10 it runs from about **72%** to **100%**. The 72 comes from 10 / (10 + 3.84), because with no failures the sum shrinks to n / (n + 1.96²).

Two warnings:

- It’s called a “95% interval”. That’s because, if you repeated the experiment many times, about 95 out of 100 ranges would include the true rate. It isn’t the probability that this particular range is right.
- It doesn’t fix cases that shouldn’t be pooled. The released version passes 10/10 when Ana asks about an order (`C01`) and 0/10 when the backpack and the jacket have to be cancelled (`C08`). Saying “it gets 50% right” describes neither of them.

## This shop’s rule

To decide between two versions you need the twelve cases unchanged and at least **ten trials per case**. It’s a minimum for deciding, not a guarantee. And there must be zero critical failures.
