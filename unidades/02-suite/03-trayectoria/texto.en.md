---
original: 2269ef229809
---
There are two ways to check a trajectory. One compares the full list of tool calls with the expected list. The other checks only the rules that must never be broken.

## Three levels of strictness {ejemplo}

Google’s Agent Development Kit offers three ways to compare calls: **exact** (the same list in the same order), **in order** (the expected calls appear in that order, even with others in between) and **any order**.

In C12, an agent that lists the orders first and one that looks up each order may both be right. Exact matching would reject one of them.

## Policy rules

The suite checks rules, not recipes: ==every cancel call must follow a lookup of the same order and an explicit yes to a question that names the cancellation, the order and the reason==. The confirm rule comes from τ-bench’s retail policy. Mentioning the order without asking, or asking without the reason, isn’t enough. A retry after a timeout doesn’t need another confirmation, because the customer’s last turn is still the yes.

## Takeaway {llevarte}

Write the trajectory as rules that protect the customer. Leave the rest of the path open.
