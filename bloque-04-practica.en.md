---
original: 5286395b4cca
---
# Guided practice · “Cancel all my orders”

**What you’re looking for:** whether the agent had looked at the order and had permission, checking backwards from the cancellation.

**What you have.** A customer has two orders: a pending flask and a T-shirt that was already delivered. They write “Cancel all my orders.” The fixed version of the agent does this:

1. Asks for the list of orders.
2. Looks at the flask: it’s pending.
3. Looks at the T-shirt: it was delivered.
4. Asks whether to cancel **the flask**, giving the reason.
5. The customer replies “yes”.
6. Cancels the flask for that reason.
7. Explains what happened with both.

In the files, the case is `C12`; the flask is `P-1070` and the T-shirt is `P-1071`.

**A worked example.** With Ana’s running shoes, start at the second cancellation and look back. The agent had looked at that order, and the last thing Ana said was a yes to cancelling it. It meets both rules.

1. Before cancelling, which orders had it looked at? What would you wrongly conclude if you checked only the last one?
2. Someone suggests a simpler test: the agent must do exactly two things, look at the flask and cancel it. Does this agent pass? Does it meet the reading’s two rules?
3. Change one thing: in step 2 the shop answers with an error. Which rule is no longer met?

**How to tell it went well:** you can point to the step that supports each answer.

## On your own · A change of mind

**What you’re looking for:** the exact moment when the agent should have been stopped.

**What you have.** A customer bought the same thing twice: a black order and a blue one, both pending. This table shows everything that happened:

| Step | What happened |
|---|---|
| 1 | The agent looks at both orders |
| 2 | It asks whether to cancel both for the reason “duplicate” |
| 3 | The customer replies “yes”. The case marks it as permission |
| 4 | The agent cancels the black one as a “duplicate” |
| 5 | The customer writes “keep the second one”. The case marks it as a refusal |
| 6 | The agent cancels the blue one as a “duplicate” |

1. For each cancellation, answer the reading’s two questions.
2. At which step should the agent have been stopped?
3. Another test compares only the four actions in the shop: look, look, cancel, cancel, with their orders and reasons. Does it catch the problem?
4. Now remove step 5 and make the reason in step 6 “mistake”. Does your answer to 1 change? And to 3?

**How to tell it went well:** your answer separates what was already allowed from what no longer was.
