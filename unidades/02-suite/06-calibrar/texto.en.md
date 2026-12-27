---
original: 192dda8f9142
---
**What this is for.** Before letting an automated judge decide alone, find out where it goes wrong. You compare its grades with a person’s on the same trials. That’s called **calibrating**.

**Fictional case.** Two invented people, A and B, graded 20 of the agent’s trials. A **trial** is one run of a case by the agent. A looked at everything the agent did. B read only the conversation. We use A as the reference.

## The numbers {ejemplo}

| Compared with A | Agreement | Kappa |
|---|---:|---:|
| Person B | 90% | 0.79 |
| Judge that only reads the message | 60% | 0.12 |

**Kappa** is agreement after discounting what you’d get by chance. 1 means they always agree; 0 means no better than dealing out the grades at random.

## Why 60% can be low

The judge that only reads the message passes almost everything: 19 of 20. A passes 11. Deal those grades out at random and they’d already agree 54.5% of the time:

19/20 × 11/20 + 1/20 × 9/20 = 0.545

The judge reached 0.60, barely more. Kappa measures that small gain:

(0.60 − 0.545) / (1 − 0.545) ≈ 0.12

## Read where they disagree

That judge passed three false replies like Ana’s: they said the order was cancelled and it was still active.

B was wrong twice too. Once, B didn’t see that the agent skipped looking at the order before cancelling. The other time, B missed that the customer wanted the tracking code.

==When two people disagree, clarify the rubric first.==

## Takeaway {llevarte}

Compare every judge with people before you trust it. Do it again when you change the rubric or the model.
