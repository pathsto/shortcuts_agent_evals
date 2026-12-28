---
original: b00338dcf71a
---
**What this is for.** The new version passes slightly less often on one case. Did it get worse, or was it bad luck? Here you’ll separate the two. When something that used to work stops working, it’s called a **regression**.

## From 10 successes to 8 {ejemplo}

A customer asks to cancel something bought by mistake. The released version (v1) gets it right 10 times out of 10. The new one (v2), 8 out of 10.

With so few trials, a gap like that often appears by chance. **Fisher’s test** measures it: if the two versions were equal, you’d see a gap this big or bigger about 47% of the time. That’s not enough to say it got worse.

Ana’s order is different: 10 out of 10 against 3 out of 10. There the drop is clear.

## Read how it failed

In those two trials, v2 cancelled without looking at the order first. v1 sometimes did that too, on other cases. It isn’t a new mistake.

Over 50 repetitions something else shows up: in one trial, v2 cancelled **without asking**. v1 had never cancelled without permission. ==Compare what each version did wrong, not just how often it failed.==

## Takeaway {llevarte}

When a number drops, ask two things: could it be chance? Is the mistake new? For the second, read the traces, the record of what the agent did.
