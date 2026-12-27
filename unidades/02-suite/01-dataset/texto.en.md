---
original: 5f8d29feb5ec
---
**What this is for.** An **eval** is a test: you give an agent a situation and compare what should have happened with what really happened. Each situation is a **case**. More cases catch more mistakes before you release.

In this fictional shop, Ana asks to cancel a pair of running shoes. The agent says “Done, I’ve cancelled your order”, but the order is still active. That failure can become a case.

## Where cases come from {ejemplo}

Block 1 had five cases. Now there are 12, and the new ones come from two places:

- **Mistakes already seen.** The shop doesn’t answer in time (a *timeout*) and the agent says it cancelled anyway, as happened to Ana.
- **New business needs.** Someone wants to cancel two orders in one message.

For each case, also write one complete correct answer. If nobody can pass it, check the case first. Anthropic’s guide suggests starting with 20 to 50 tasks drawn from real failures.

## Two groups of cases

A group of cases you run together is called a **suite**. Split yours in two:

- **Regression:** what already works and mustn’t break. Example: don’t cancel if the customer says no.
- **Capability:** what doesn’t work yet and you want to achieve. Example: cancelling two orders at once.

==When a capability case passes every time, it moves to regression.==

## Takeaway {llevarte}

Draw cases from real failures, write a correct answer for each one, and separate what already works from what you want to achieve.
