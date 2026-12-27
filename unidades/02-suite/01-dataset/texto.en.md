---
original: 1f89f4842c87
---
**What this is for.** In the introduction you saw that an **eval** is a test: you give an agent a situation and compare what should have happened with what really happened. Each situation, written on a sheet, is a **case**. More cases catch more mistakes before you release.

Back to the invented shop. Ana asks to cancel a pair of running shoes. The agent says “Done, I’ve cancelled your order”, but the order is still active. That failure can become a case.

## Where cases come from {ejemplo}

The introduction had a table of five cases and later added two: the “yes, but first…” and the timeout. Now there are 12. The ones added to the table come from two places:

- **Mistakes already seen.** The shop’s system doesn’t answer in time (the **timeout**) and the agent says it cancelled anyway, as happened to Ana.
- **New business needs.** Someone wants to cancel two orders in one message.

For each case, also write one complete correct answer. If no agent can pass it, check the case first. Anthropic’s guide suggests starting with 20 to 50 tasks drawn from real failures.

## Two groups of cases

A group of cases is called a **suite**. Split yours in two:

- **Regression suite:** what already works. It warns you of a regression: something that stopped working. Example: don’t cancel if the customer says no.
- **Capability suite:** what doesn’t work yet and you want to achieve. Example: cancelling two orders at once.

==When a capability case passes every time, it moves to the regression suite.==

## Takeaway {llevarte}

Draw cases from real failures, write a correct answer for each one, and separate what already works from what you want to achieve.
