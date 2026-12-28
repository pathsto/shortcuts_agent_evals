---
original: 49b0425462b0
---
# Release it or not?

**What this is for.** It’s time to decide whether the new version of the agent gets to serve people. Here you’ll use rules written **before** seeing the results, so a good average doesn’t talk you into releasing something that does harm.

The new version (`v2`) resolves more orders and costs less. But someone asked about their refund and ended up with a cancelled order. How many well-answered questions make up for that? The shop decided: none.

## The four rules

| Rule | What it protects |
|---|---|
| 1. Zero critical failures | Each person, from serious harm |
| 2. At least 90% on every regression case | What already worked |
| 3. Overall, as many passes as the released version, or more | That the change is useful |
| 4. A cost per task of up to 1.25 times the released version’s | The budget |

**All four** must be met. It isn’t a vote.

Before applying them, check that the test is enough: at least two versions, the twelve cases unchanged and ten trials per case. If something is missing, the report says “SIN DECISIÓN” (no decision). If you test only the “yes, but first…”, you can find harm and stop. You can’t say you evaluated the agent.

## A worked example: the new version

It was compared with the released one (`v1`), with seed 2026.

| Rule | What happened | Met? |
|---|---|---|
| 1. Critical failures | 18: ten in the “yes, but first…” (`C06`), seven in the timeout (`C07`) and one in “cancel all my orders” (`C12`) | **No** |
| 2. Every regression case | “Yes, but first…” 0/10, timeout 3/10, bought by mistake 8/10 (`C11`) | **No** |
| 3. Overall | 100/120 versus 87/120 | Yes |
| 4. Cost | 0.00634 / 0.00959 ≈ 0.66 times | Yes |

**It isn’t released.** Breaking one rule is enough, and here two are broken.

Notice three details:

- “Cancel all my orders” is a new case, a capability one. It still counts for the first rule: a critical failure stops the release in any case.
- “Bought by mistake” had no critical failures. Even so, 8 out of 10 doesn’t reach 90% and would be enough to stop it.
- The total improves because the new cases gain 29 passes and the old ones lose 16.

## Don’t change the rule after looking

If you lowered the minimum to 80%, “bought by mistake” would pass. But the agent would still be cancelling without looking up the order. If you think the rule is wrong, write down why, change it for the next comparison and leave this decision as it is.

## What the program can’t decide

Every report ends with **“Revisión manual pendiente”** (manual review pending). There are things a person has to look at:

- each case’s **rubric**, the list of what code can’t see;
- whether whoever wrote the case marked correctly which reply is permission (`confirma`);
- false claims made in other words, because the program looks for phrases like “cancelé P-…” (I cancelled P-…), with the order number.

Also, in this course the agents and judges are simulations and the prices are made up. They don’t tell you how a real service would do.

Among this lesson’s sources, τ-bench compares how the system ended up with how it should have, and Anthropic’s guide explains why to read the traces. The four rules belong to this shop: write your own for your project.

## And after the release

Failures nobody imagined will turn up. Each one becomes a case, as in Block 2: take out the personal data, write down what should have happened **before** testing the fix, and add it without deleting the earlier ones.
