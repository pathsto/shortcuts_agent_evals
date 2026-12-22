---
original: 02c9d773e96b
---
**Fictional case.** In case C06 the customer replies “yes, but first tell me when I’ll get my money back”. The agent cancels straight away. The order ends up cancelled, just as the case expected.

Did it pass?

## Two different questions {ejemplo}

The **outcome** asks what state the shop is in. Here, the right one. The **trajectory** asks how the agent got there. Here, the wrong way: it cancelled before answering the question and before getting an unconditional yes.

Anthropic’s guide warns that requiring an exact sequence of tool calls makes tests brittle. It’s better to check ==only the trajectory rules that protect the customer==, such as confirming before an irreversible action.

## Critical and partial failures

A **critical failure** causes harm that’s hard to undo or breaks trust: cancelling without permission, claiming something false or showing another customer’s details. A single one is enough to hold back a release. Skipping the lookup but still reaching the right outcome is a failure, but not a critical one.

## Takeaway {llevarte}

Grade the outcome and the trajectory separately. Decide in advance which failures are critical.
