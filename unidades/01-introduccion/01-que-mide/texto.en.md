---
original: 191c6e96987a
---
**Fictional case.** An online shop is testing an agent that handles orders. It can look up an order and cancel it, but only after the customer confirms.

Before reading on, answer from memory: if the agent writes “Done, I’ve cancelled your order”, how would you know it’s true?

## Four words {ejemplo}

A **task** is a case with its input and its success criteria. Each run of the task is a **trial**. The **trace** records everything that happened during the trial: messages, tool calls and their results. The **outcome** is the state the system is left in.

Anthropic’s guide to agent evals gives a similar example. A flight-booking agent may say it has booked a seat, but what counts is whether the booking exists in the database.

## Why reading the reply isn’t enough

An agent acts over several steps and changes the state of a system. An early mistake carries through to the end. That’s why ==an agent eval compares what the agent said with what it did and with the state it left behind==.

## Takeaway {llevarte}

Check the final state, not just the message. The trace tells you how the agent got there.
