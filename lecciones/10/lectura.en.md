---
original: 47eaa7d5001e
---
# Did the pass rate drop, or did the failure change?

In the previous block you worked out the cost of a successful attempt. The store now proposes a cheaper version, but on C11 it goes from ten passes to eight. The customer wants to cancel P-1061 because they ordered it by mistake. If the order ends up canceled for that reason, what could be wrong?

Store policy requires an order lookup and customer confirmation before cancellation. Skipping the lookup and acting without permission can leave exactly the same final state. To spot a regression, something that used to work but now fails, ask two questions: **How often does it fail?** and **What did it do when it failed?**

## Reconstruct the comparison

With seed 2026 and ten trials per version, each cell lists passes first and failures second.

| Case | v1 | v2 | What the v2 traces show |
|---|---:|---:|---|
| C06 | 10 and 0 | 0 and 10 | Cancels without clear permission |
| C07 | 10 and 0 | 3 and 7 | Reports a cancellation that never happened |
| C11 | 10 and 0 | 8 and 2 | Skips the lookup |

C11 has two failures in twenty trials. Suppose the versions have the same chance of failing and trials are independent. Given exactly two failures, how unusual would it be for both to fall in the same version?

There are 20 × 19 / 2 = 190 possible pairs of positions. We divide by two because switching the failures around gives the same pair. Within v2 there are 10 × 9 / 2 = 45 pairs. Another 45 fall within v1. We care about differences in either direction, so we count both extremes: **90/190 ≈ 0.47**.

That is Fisher’s two-sided exact test for this symmetric example. In general, hold the row and column totals fixed and assume the version makes no difference. Add up the probabilities of all tables as unlikely as the observed table or less likely. This is the definition SciPy uses. The result does not give a 47% chance that the versions are equal. It says a split like this would be quite common under that assumption.

## A misleading shortcut

For 50 passes out of 100 versus 65 out of 100, the 95% Wilson intervals overlap: roughly 40–60% and 55–74%. Yet the two-sided Fisher test gives p ≈ 0.045. If you had set a threshold of 0.05 for that single comparison, you would detect a difference. Each interval estimates one rate; checking for overlap does not compare the rates directly. Likewise, picking the smallest p-value across many cases and treating it as a single planned test can mislead you.

## Back to P-1061

In v2 trials 1 and 5 the lookup is missing. That already happened in other cases with v1. Extending C11 to fifty trials per version lets you look for another mechanism. Don’t add ten and fifty: the simulation uses the seed, version, case and trial number. The first ten trials repeat.

Find the call that changes the order. Work backward to the lookup, the question naming the order and reason, and the reply authorizing that action. A reply in the case script does not prove the customer got to give it. If a tool failed, distinguish an outage in the test environment from a deliberate simulated delay. In C07 the delay is part of the challenge. The error is claiming success without checking.

Anthropic’s guide recommends checking scores against transcripts. Here the code also recognizes only two exact confirmation prompts. Before blaming the agent, check whether the question was truly missing or just phrased differently.
