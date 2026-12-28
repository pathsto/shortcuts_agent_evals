---
original: c4bce0f5504d
---
**What this is for.** Every time an agent works it costs money, whether it goes well or badly. To compare versions, it helps to know how much you pay for each request that’s **properly resolved**.

## Same bill, two sums {ejemplo}

**Prices invented for practice.** v1 is the released version, v2 is the new one and v2.1 is the new one after fixes.

| Version | Dollars per trial | Passed | Dollars per success |
|---|---:|---:|---:|
| v1 | 0.00959 | 87 of 120 | 0.01323 |
| v2 | 0.00634 | 100 of 120 | 0.00761 |
| v2.1 | 0.00756 | 120 of 120 | 0.00756 |

v2 costs less per trial. But v2.1 costs slightly less per success, because it never fails on these cases.

## What you pay for

Models charge by **tokens**, small pieces of text. At every step the agent rereads its instructions and the whole chat. That’s why longer instructions cost more even when the result is the same.

==The table doesn’t show what it costs to fix a mistake==, such as an order cancelled without permission.

## Takeaway {llevarte}

Look at cost per success as well as cost per trial. Set the cap before you see the numbers.
