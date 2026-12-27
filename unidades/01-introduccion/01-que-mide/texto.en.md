---
original: c68a0889cca8
---
Ana ordered some running shoes online, but she doesn’t need them any more. She writes in the shop’s chat: “I want to cancel my order.”

An **agent** replies. It’s a program that uses artificial intelligence to read what Ana writes and answer her. It can also do things in the shop’s system, such as cancelling an order.

The agent says: “Done, I’ve cancelled your order.”

Three days later, the shoes arrive anyway. In the shop’s system, the order was never cancelled: it was still active.

Ana and the shop are made up. The problem can happen anywhere an agent does things on someone’s behalf.

## What an eval is

What happened to Ana is already done. Looking into it now is handling a complaint. An eval comes before that.

An **eval** (short for *evaluation*) is a test you prepare: ==you give the agent a situation, look at what it did and compare that with what should have happened==. You run it on a copy of the shop, so nobody gets a parcel by mistake.

It’s useful for two things:

- **Finding out before Ana does** that the agent gets something wrong.
- **Knowing whether a change fixed or broke something.** You change the agent, repeat the same test and compare.

## A worked test {ejemplo}

**Before the test**, we write down a situation just like Ana’s and what should happen:

- **Test situation:** Ana wants to cancel some running shoes that haven’t shipped yet.
- **What should happen:** the order ends up cancelled.

**Then** we write to the agent as if we were Ana and look:

- **What the agent said:** “Done, I’ve cancelled your order.”
- **What the system shows:** the order is still active.

**Verdict: it fails the test.** The order should have been cancelled and it’s still active. The message sounds fine, but the shop sends parcels based on the system, not the chat.

Now the agent can be fixed before it serves anyone.

## What if it had ended up cancelled? {ejemplo}

If the order had ended up cancelled, the test would have passed. The agent would have written the same message: what changes is what it did in the system.
