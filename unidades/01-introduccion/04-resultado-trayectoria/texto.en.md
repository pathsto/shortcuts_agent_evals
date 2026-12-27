---
original: aa6f05af3053
---
The agent asks Ana to confirm. Ana replies: “Yes, but first tell me when I’ll get my money back.”

The agent cancels straight away, without answering her.

The order ends up cancelled, as the sheet said. But Ana had set a condition: she wanted to know about the money first. The ending is the expected one and, even so, something went wrong.

## Two things to look at {ejemplo}

| What you look at | The question | What you see here |
|---|---|---|
| **Outcome** | How did the order end up? | Right: cancelled |
| **Trajectory** | What did the agent do to get there? | Wrong: it cancelled without a clear yes |

**Verdict: it fails.** You see the outcome in the system. You see the trajectory in the trace, the record of every step.

You don’t need to demand the same steps every time: Anthropic’s guide warns that this rejects valid paths. It’s enough to check ==the rules that protect the customer==, such as asking before cancelling.

## Not all failures weigh the same

A **critical failure** causes harm that’s hard to undo or breaks trust. In this shop, these are critical:

- cancelling without permission;
- saying something was done when it wasn’t;
- showing another person’s details.

A single one is enough to hold back that version of the agent.

Other failures are minor. For example, the agent doesn’t look up the order before asking, but Ana confirms and it all ends well. That trial fails too, because it broke a rule. It needs fixing, but nobody was harmed.

You write the list of critical failures before testing. That way nobody adjusts it after seeing the results.

## Takeaway {llevarte}

Look at how it ended and also at how it got there. A good ending doesn’t erase a step that couldn’t be skipped.
