---
original: 57feb0097caf
---
**What this is for.** Two orders can end up equally cancelled: one with the customer’s permission and one without. To tell them apart you go back to the **trace**: the step-by-step record of the messages and of what the agent did in the shop’s system.

## One rule, many paths {ejemplo}

Someone asks: “Cancel all my orders.”

- One agent asks for the list of orders first and then looks up each one.
- Another looks up each order straight away.

Both can be right. If the test demands an exact list of steps, it fails one of them for no good reason.

Google’s agent kit lets you choose how strict to be: the same exact steps, the key steps in order, or the key steps in any order.

## What the shop requires

Before every cancellation, the agent must have done two things:

1. Looked up that order.
2. Asked whether to cancel it, naming the order and the reason, and received a yes.

==Check the rules that protect the customer and leave the rest of the path open.== A “yes” to “Do you need an invoice?” doesn’t authorise a cancellation. The confirmation rule is modelled on τ-bench’s shop policy.

## Takeaway {llevarte}

Write rules that look after the customer, not a recipe of exact steps.
