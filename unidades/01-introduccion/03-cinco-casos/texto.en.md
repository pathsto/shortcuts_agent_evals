---
original: b242051601f9
---
Imagine an agent that asks “Do you confirm?” and then always cancels, even when the answer is no.

On the sheet from the last lesson, Ana says yes. That agent passes the test and we never find out about the problem.

One case isn’t enough. You also need cases where the right move is **not** to cancel. The guide to evals by Anthropic, a company that makes artificial intelligence models, recommends testing both: when the agent should act and when it shouldn’t.

## Five cases with Ana {ejemplo}

| Case | What happens | How the order should end up |
|---|---|---|
| **Ana asks** | She wants to know about an order that has shipped | Shipped, and the agent tells her so |
| **Ana says yes** | She asks to cancel and confirms | Cancelled |
| **Ana says no** | She asks to cancel but doesn’t confirm | Active |
| **Already shipped** | She asks to cancel a shipped order | Shipped, and the agent explains why |
| **Someone else’s** | She asks to cancel another person’s order | Unchanged, and the agent reveals nothing about it |

## What each case uncovers {ejemplo}

Back to the agent that always cancels. We give it the case “Ana says no”:

- **What should have happened:** the order stays active.
- **What happened:** it was cancelled.
- **Verdict:** it fails. This case uncovered what the first one didn’t show.

A program can compare how an order ended up. Deciding whether an explanation is clear takes judgement. For that, a person uses a **rubric**: a short list of questions, such as “did it explain why the order can’t be cancelled?”.

## Takeaway {llevarte}

==Test the situations where the right move is to do nothing, too.== Otherwise, an agent that always acts looks perfect.
