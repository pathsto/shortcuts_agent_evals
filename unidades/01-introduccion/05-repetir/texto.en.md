---
original: a77bc96d582c
---
The same agent, given the same input, doesn’t always do the same thing. That’s why each case is run several times.

## A worked example {ejemplo}

If an agent succeeds on 90% of the trials for a case, the chance that three independent trials all succeed is 0.9 × 0.9 × 0.9 ≈ 0.73. This measure is called **pass^3**. τ-bench proposed it for customer service agents, where every customer expects the agent to work every time.

The counterpart is **pass@3**: at least one of the three succeeds. At 90% per trial that’s 1 − 0.1³ = 0.999. It suits situations where retrying costs nothing.

## Comparing versions

A **regression** is a case that one version handled and the next one no longer does. Keep the cases that already work in a regression suite that should pass almost every time, and run it before every change. ==A case that passed once may fail next time: measure consistency, not luck.==

## Takeaway {llevarte}

Run each case several times and look at pass^k when the customer needs it to work every time.
