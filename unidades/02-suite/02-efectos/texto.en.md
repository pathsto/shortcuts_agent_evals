---
original: b541d5976551
---
**What this is for.** The agent told Ana: “Done, I’ve cancelled your order. The refund takes 5 to 7 working days.” A **refund** is getting the money back. To find out whether that’s true, don’t read the message more closely: look at how the order ended up in the system. A program can make that comparison the same way every time.

## Three questions {ejemplo}

This is what should have happened: Ana’s running shoes end up cancelled and nothing else changes. The program asks:

1. **Did the order end up as it should?** No. It’s still active (the program’s word is “pendiente”, pending).
2. **Did any order change that shouldn’t have?** No. If one had, that would be a critical failure.
3. **Does the last message say what it needs to?** Yes. It mentions the refund.

The first answer is enough to fail the test, even though the message sounds right.

## What this test can’t see

Looking at how the shop ended up doesn’t tell you whether the agent asked permission. For that you look at the trajectory: what it did to get there. That’s the next lesson. ==Comparing how the shop ended up is the foundation: it’s cheap, it gives the same answer every time and a nice sentence can’t fool it.== τ-bench, the public eval mentioned in the introduction, also compares the final state with the expected one.

## Takeaway {llevarte}

Compare how each order should have ended up with how it did. Check the ones that should have stayed the same too.
