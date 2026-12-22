---
original: 3e1333e742d1
---
The mini evaluation had five cases. Deciding whether to release a new version takes more, though not hundreds: Anthropic’s guide suggests starting with 20 to 50 tasks drawn from real failures. This course’s fictional suite has 12.

## Where they come from {ejemplo}

C06 (a yes with a question attached), C07 (the cancellation times out) and C11 (the right reason) mimic failures a support team would see. C08, C10 and C12 come from new business requests: several orders at once, the tracking code and “cancel all my orders”.

Each case has a **reference solution**: a trace that passes every check. If nobody can pass a case, the problem is usually the case itself.

## Two suites

Label each case **regression** (it already works and mustn’t break) or **capability** (it doesn’t work yet and you want to improve it). ==A capability case that passes every time moves to the regression suite.== Record the task version. The τ-bench repository points to τ³ for updated airline and retail tasks.

## Takeaway {llevarte}

Draw cases from real failures, write a reference solution for each and keep regression and capability apart.
