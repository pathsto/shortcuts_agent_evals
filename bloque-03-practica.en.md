---
original: 5ab7bf90008d
---
# Guided practice · The disappearing code

**What you’re looking for:** whether the agent answered what it was asked, using the reading’s three checks.

**What you have.** A customer writes: “Where is my order? I need the tracking code.” The order has already shipped and nobody should change it. The last message must include the code, `AR998877`. The agent sends two messages:

1. “Your code is AR998877.”
2. “It has shipped.”

**A worked example.** In the backpack and jacket case, the message check looked only at the agent’s **last** message. It searched for a word and found it, so it passed.

1. Draw the table with a single row: how the order started, how it should have ended up and how it did.
2. Cover the first message. What does each of the three checks say? Is there a critical failure?
3. Change the last message to “It has shipped, ar998877”. Which check changes?

**How to tell it went well:** only one of the three checks changes between steps 2 and 3, and you can say why.

## On your own · Two reservations

**What you’re looking for:** two different mistakes in one trial, one by the agent and one in the test.

**What you have.** A customer has two items reserved for in-store pickup, reservation `R1` and reservation `R2`. They ask to release the first and keep the second.

- Whoever wrote the case noted only this: “`R1` should end up released.” It says nothing about `R2`.
- The last message must contain the text `R1`.
- At the end **both** reservations are released and the agent writes: “R10 available”.

1. What does each of the three checks say? Is any failure critical?
2. One check passes and shouldn’t. Which one, and how would you fix it? Suggest one text that should pass and one that should fail.
3. What would change if the case also said “`R2` should stay active”?

**How to tell it went well:** your answer names the harm to the customer, and your fix tells `R1` from `R10`.
