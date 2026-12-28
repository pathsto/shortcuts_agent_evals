---
original: 60c639ba83de
---
**What this is for.** Everything so far was leading here: deciding whether the new version can serve customers.

**Fictional case.** Before testing, the shop’s team wrote four rules. The new version is released only if it meets all of them.

## The decision on v2 {ejemplo}

| Rule | What happened | Met? |
|---|---|---|
| No critical failures | There were 18 | No |
| 90% or more on every case that already worked | Three cases fell below | No |
| Pass at least as much overall as v1 | 83% against 72% | Yes |
| Cost at most 1.25 times as much as v1 per task | It costs 0.66 times | Yes |

**Don’t release.** Passing more and costing less doesn’t make up for cancelling without permission.

## After the fix

The failed trials showed what to fix:

- treat “yes, but…” as a question;
- look at how the order ended up before reporting, which is what went wrong with Ana;
- never cancel without a yes.

The fixed version (v2.1) passes 120 of 120, has no critical failures and meets all four rules. ==That proves it passed these cases, not that it will never fail.== Every new failure that turns up becomes another case.

## Takeaway {llevarte}

Write the rules before you see the numbers. Say what was met, what wasn’t and what went untested.
