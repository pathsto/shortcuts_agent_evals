---
original: e6731fa2c7ac
---
# Does it fail more, or fail differently?

**What this is for.** A cheaper version of the agent comes out and a number drops a little. Did something break, or was it chance? Here you’ll learn to ask two questions: **how often does it fail?** and **what did it do when it failed?**

When something that used to work stops working, it’s called a **regression**.

## The example: cancelling something bought by mistake

Someone asks to cancel an order because they bought it by mistake. The released version gets it right 10 times out of 10. The new one, 8 out of 10. In the other two, the order also ends up cancelled, with the right reason. What could have gone wrong?

The shop requires two things before cancelling: looking up the order and asking. If the agent skips one, the order ends up just as cancelled. The problem is in the path, not the outcome.

These are the three cases that got worse. Each was tested ten times with each version.

| Case | Released (`v1`) | New (`v2`) | What the new one did when it failed | In the files |
|---|---:|---:|---|---|
| The “yes, but first…” | 10 out of 10 | 0 out of 10 | Cancelled without clear permission | `C06` |
| Ana’s timeout | 10 out of 10 | 3 out of 10 | Said it cancelled when it hadn’t | `C07` |
| Bought by mistake | 10 out of 10 | 8 out of 10 | Didn’t look up the order first | `C11` |

Going from 10 to 0 leaves no doubt. What about going from 10 to 8?

## A worked example: could 10 versus 8 be chance?

Imagine the two versions are equally good. There were two failures in the 20 trials. How unusual would it be for both to land on the same side?

1. **How many pairs of trials are there?** 20 × 19 / 2 = 190. You divide by two because the order doesn’t matter.
2. **In how many do both failures belong to the new version?** 10 × 9 / 2 = 45.
3. **And to the released one?** Another 45. They count too, because the question is about a difference in either direction.
4. **Add them up:** 90 out of 190 ≈ **0.47**.

Even if they were equal, something like this would happen almost half the time. **With this data you can’t say the new one fails more.** You can’t say they’re equal either.

This sum is called **Fisher’s exact test**, and the result is a **p-value**. The smaller it is, the more unusual that difference would be by chance. It isn’t the probability that the versions are equal. For other numbers, a program such as SciPy works it out.

## Two shortcuts that mislead

**Checking whether the ranges touch.** One version gets 50 out of 100 right and another 65 out of 100. Their Wilson intervals, the reasonable ranges from Block 8, run from 40 to 60% and from 55 to 74%. They overlap, and many people would say “there’s no difference”. But Fisher’s test gives p ≈ 0.045: that would be fairly unusual by chance. Each range is about one version only. To compare two, compare them directly.

**Hunting for the smallest p.** If you look at many cases, one will seem unusual purely by chance. Decide beforehand which one you’ll look at and what value will convince you. A common one is 0.05.

## Read what happened

In both failed trials, the new version didn’t look up the order. The released one sometimes did the same in other cases. Could there be another problem hiding? In the practice you’ll read fifty trials per version.

Don’t add ten and fifty. The simulation repeats the first ten, so they’re already among the fifty.

To read a trace, find the moment of the cancellation and work backwards:

1. Did it look up that order?
2. Did it ask, naming the order and the reason?
3. Did the customer say yes to that? Check that the reply is in the trace. Being written on the sheet doesn’t prove they got to say it.

Before you blame the agent, rule out two other things:

- **The test broke.** If the server went down, it isn’t the agent’s fault. Ana’s timeout is different: it’s there on purpose. The mistake was saying it had cancelled without checking.
- **The program didn’t understand.** It recognises only two exact ways of asking. The agent may have asked in other words.

Anthropic’s guide also recommends reading the traces to check that the grades are fair.
