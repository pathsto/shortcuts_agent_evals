---
original: 05d99290a478
---
**What this is for.** Two orders can end up equally cancelled: one with the customer’s permission and one without. To tell them apart you read the **trace**: the ordered record of the messages and of everything the agent did in the shop.

## One rule, many paths {ejemplo}

Someone asks: “Cancel all my orders.”

- One agent asks for the list of orders first and then looks at each one.
- Another looks at each order straight away.

Both can be right. If the test demands an exact list of steps, it fails one of them for no good reason.

Google’s agent kit lets you choose how strict to be: the same exact steps, the key steps in order, or the key steps in any order.

## What the shop requires

Before every cancellation, the agent must have done two things:

1. Looked at that order.
2. Asked whether to cancel it, naming the order and the reason, and received a yes.

==Check the rules that protect the customer and leave the rest of the path open.== A “yes” to “Do you need an invoice?” doesn’t authorise a cancellation. The confirmation rule is modelled on τ-bench’s shop policy.

## Takeaway {llevarte}

Write rules that look after the customer, not a recipe of exact steps.
