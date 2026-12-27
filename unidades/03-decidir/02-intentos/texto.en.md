---
original: faefff5f433c
---
**What this is for.** If you test an agent only once, it can pass by luck. Here you’ll see what changes when you repeat, and why every trial has to start from scratch.

## A tie that wasn’t {ejemplo}

This lesson compares the released version (**v1**) with the new one (**v2**) on the 12 cases.

- **One trial per case:** they tie. Each passes 9 of 12.
- **Ten trials per case:** v2 passes more, but collects 18 critical failures, such as cancelling without permission.

With one trial per case there were already 2 critical failures, but you couldn’t tell whether they were bad luck or something that keeps happening.

## Ten successes aren’t a guarantee

If a case goes well 10 times out of 10, its true rate could be 100%, but it could also be 80%. A calculation called the **Wilson interval** gives the reasonable range: 72% to 100%. A failure that happens once in 50 may not show up.

**Always start from scratch.** If one trial cancels Ana’s order and the next finds it already cancelled, the second tests nothing. ==Every trial starts with the shop as new.== A **seed**, a number that fixes the randomness, lets you repeat the test and get the same result.

## Takeaway {llevarte}

Repeat each case from scratch. Show the range, not just the percentage.
