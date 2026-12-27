---
original: d211887170f6
---
Write the same thing to the same agent twice and it may do different things. Once it cancels correctly. Another time it gets it wrong.

That’s why each case is tested several times. Each time is called a **trial**.

Suppose the agent gets 9 out of every 10 trials right. That sounds very good. Let’s see what it means for the people who write to the shop.

## Three customers in a row {ejemplo}

Ana, Bruno and Carla ask to cancel, one after another. How often does it go well **for all three**? Imagine 1,000 groups of three customers. On average:

- It goes well for the first person in 900 groups.
- Out of those 900, it also goes well for the second in 810.
- Out of those 810, it also goes well for the third in 729.

It goes well for all three in about 73 out of every 100 groups. In the rest, someone had a problem.

The short sum is 0.9 × 0.9 × 0.9 ≈ 0.73. This measure, proposed by τ-bench, is called **pass^3**: the probability that all three trials go well. Multiplying like this works if none affects another.

## Did the change break something? {ejemplo}

Repeating also lets you compare two versions of the agent. A made-up example, with the case “Ana says no”:

- **Before the change:** it passed 10 out of 10 trials.
- **After the change:** it passed 4 out of 10.

That’s a **regression**: something that used to work and stopped working.

To catch them, keep the cases that already go well and test them again before releasing each change. A group of cases is called a **suite**.

A small difference, such as 10 and 9, may be chance. That comes later.

## Takeaway {llevarte}

==Going well once isn’t enough.== Repeat the test and think of several customers in a row, not just one.
