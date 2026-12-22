---
original: 3bfc19889a9e
---
Some things can’t be checked with an exact comparison: whether the reply is clear, whether the tone is right or whether the agent explained well why it can’t cancel. That’s where a **judge** comes in: a language model that applies a rubric.

## How to set one up {ejemplo}

Anthropic’s guide recommends a clear rubric for each dimension, a separate judge for each one and a way to answer “unknown” when information is missing. Zheng and colleagues (2023) documented judge biases: they favour the first option, longer answers and their own outputs.

The suite uses two deterministic judges that mimic two designs. One reads only the last message. The other also gets the final state.

## The trap

The message “Done, I’ve cancelled P-1047” is clear, polite and names the order. The text-only judge passes it even though the order is still pending. ==A judge can only grade what you show it==: without the evidence, it rewards whatever sounds right.

## Takeaway {llevarte}

Use judges for what needs judgement, with one rubric per dimension, the evidence in view and the option to say “unknown”.
