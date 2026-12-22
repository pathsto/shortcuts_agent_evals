---
original: cf11def84541
---
τ-bench grades without reading the conversation: it compares the final database state with the goal state. It’s fast and cheap, and a well-written message can’t talk it round.

## Three questions for the state {ejemplo}

The suite runs three outcome checks:

1. **Final state.** In C09, `esperado.estados` lists P-1042 as pending. Changing only its final state to cancelled fails this check without triggering a critical alert.
2. **No unintended effects.** In practice case C14, P-2090 exists at the start and is absent from `esperado.estados`. Changing its state is a critical failure.
3. **Final message.** It contains what it has to say, such as the code AR998877 in C10.

## What it can’t see

The state doesn’t show whether the agent asked permission or said something false about an order that didn’t change. For that you have to read the trace. ==A deterministic grader on the state is the foundation: cheap, repeatable and hard to fool==, but it isn’t enough on its own.

## Takeaway {llevarte}

Start by comparing states. Always include a check on what shouldn’t have changed.
