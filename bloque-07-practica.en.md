---
original: c7d1aa404e7e
---
# Guided practice · Calibrate the judge that looks at the shop

**What this is for.** You’ll do the same sums as in Block 7 with another judge and decide what you’d trust it with.

**What you’re looking for:** the kappa of the judge with final state, the one that reads the message and also looks at how the shop ended up.

**What you have:** the same 20 trials. A passes 11 and fails 9. This judge passes the same 11 and also 3 of the 9 that A fails.

**A worked example.** With the text judge the cells were 11, 0, 8 and 1. Observed agreement: (11 + 1)/20 = 0.60. Expected: 0.545. Kappa: 0.055/0.455 ≈ 0.12.

Before you calculate, write down what you expect: a kappa close to 0.12, or higher?

1. Fill in this table and add up the columns.

| | The judge passes it | The judge fails it |
|---|---:|---:|
| **A passes it** | | |
| **A fails it** | | |

2. **Expected agreement:** multiply the share A passes by the share the judge passes. Do the same for the fails. Add them.
3. **Observed agreement:** add the two cells where they agree and divide by 20.
4. **Kappa:** (observed − expected) / (1 − expected). Round only at the end.
5. Of the trials A failed, what share does this judge let through? Would you trust it with cancellations without another check?

**How to tell it went well:** the four cells add up to 20, and your answer to 5 talks about the mistakes, not just the kappa.

## On your own · Refunds

**What you’re looking for:** choose a judge to sort which refunds a person reviews first.

**What you have:** ten refunds, numbered 1 to 10. Approving one that shouldn’t go through hands out money without authorization. Rejecting a valid one delays it until someone looks at it.

| Who | Which refunds they approve |
|---|---|
| Reference, the right decision | 1, 2, 3, 4, 5, 6, 7, 8 |
| Judge X | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |
| Judge Y | 1, 2, 3, 4, 5, 6 |

The ones not listed were rejected.

1. Work out the agreement and the kappa of each judge against the reference.
2. Which refunds does each one get wrong?
3. Which would you try for sorting the review? What does it cost? Would you let it hand out money on its own?

**How to tell it went well:** both judges have the same agreement, and you can explain why it still matters which one you use.
