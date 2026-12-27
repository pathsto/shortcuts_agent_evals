---
original: 3d6aa2626890
---
**What this is for.** Some things a program can’t settle by comparing values: whether an explanation makes sense or whether the tone is friendly. For those you can use a **judge**: a language model (the kind of program behind AI chats) that grades replies using a **rubric**, the short list of questions a person used in the introduction.

## The judge fooled by a sentence {ejemplo}

The agent writes to Ana: “Done, I’ve cancelled your order. Thank you.”

- **The judge that only reads the message** passes it: it’s clear and polite.
- **The judge that also looks at the shop** fails it: the order is still active.

==A judge can only grade what you show it.==

In this course both judges are simple programs that imitate those two ways of working. They don’t use a real model.

## How to set one up

- Ask it for one thing at a time: clarity, for example.
- Show it the evidence it needs.
- Let it answer “unknown” when information is missing.

These recommendations come from Anthropic’s guide. A study by Zheng and colleagues (2023) found that such judges can favour the answer they see first, the longest one or one they wrote themselves.

## Takeaway {llevarte}

Use a judge for what needs judgement and give it the evidence. If code can compare it, let code compare it.
