---
original: c7fd8e3419b7
---
# Guided: cancelling for the right reason

**What this is for.** You’ll work out both measures and decide which one matters to each product.

**What you’re looking for:** pass@3 and pass^3 for this case.

**What you have:** someone asks to cancel something they bought by mistake. The agent has to cancel it and record that reason. The new version (`v2`) gets it right in 8 out of 10 trials. In the files it’s case `C11`.

**A worked example.** Ana’s timeout had 3 good trials and 7 bad ones. Groups with all bad: 7 × 6 × 5 / 6 = 35. pass@3 = 85/120. Groups with all good: 1. pass^3 = 1/120.

1. Draw ten boxes and mark two failures. How many groups of three can you make from failures alone? So what’s pass@3?
2. How many groups of three are all good? Start with 8 × 7 × 6 and divide by 6. What’s pass^3?
3. What’s inside the groups that count for one measure and not for the other?

**How to tell it went well:** the all-good, all-bad and mixed groups add up to 120.

## On your own: two products

**What you’re looking for:** choose and work out the right measure for each one.

**What you have:** for each product, one case was tested six times, and it went well five times.

- **Product 1:** a tool writes four fixes for a program. A set of tests picks one that works, if there is one. Those tests are never wrong.
- **Product 2:** an agent answers four questions from different people. The replies go straight out, with nobody checking them.

1. Which measure do you use for each product, and with what k? What does it give?
2. At least how many trials per case do you need to be able to work it out?
3. What changes in product 1 if the tests sometimes accept a bad fix?

**How to tell it went well:** for each product, you can say who throws out a bad answer before it does harm.
