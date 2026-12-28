---
original: 1e9065e0ed83
---
Ana ordered some running shoes online, but doesn’t need them any more. She writes in the shop’s chat: “I want to cancel my order.”

An **agent** replies: a program that uses artificial intelligence to read what Ana writes and answer her. It can also do things in the shop’s system, like cancelling orders.

The agent says: “Done, I’ve cancelled your order.”

Three days later, the shoes arrive anyway. In the system, the order was never cancelled: it was still active.

Ana and the shop are made up, but this can happen with any agent.

## What an eval is

What happened to Ana is already done. Looking into it now is handling a complaint. An eval comes before that.

An **eval** (short for *evaluation*) is a test you prepare: ==you give the agent a situation, look at what it did and compare that with what should have happened==. You run it on a copy of the shop, so nobody gets a parcel by mistake.

It’s useful for two things:

- **Finding out before Ana does** that the agent gets something wrong.
- **Knowing whether a change fixed or broke something.** You change the agent, repeat the same test and compare.

## A worked test {ejemplo}

**Before the test**, you write down:

- **The situation:** Ana wants to cancel some running shoes that haven’t shipped.
- **What should happen:** the order is cancelled.

**Then** you write to the agent as Ana and look:

- **What it said:** “Done, I’ve cancelled your order.”
- **What the system shows:** it’s still active.

**Verdict: it fails.** The shop sends parcels based on the system, not the chat. The agent needs fixing before release.

With the same message and the order cancelled, it would have passed.

## Takeaway {llevarte}

==An eval compares what should have happened with what really happened==, not with what the agent says it did.
