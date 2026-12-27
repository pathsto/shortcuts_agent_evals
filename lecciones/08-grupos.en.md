---
original: 1de143d6f158
---
# Three trials, two promises

**What this is for.** An agent doesn’t always do the same thing. If it gets some right and some wrong, you have to decide what counts as “it works”. There are two measures for that, and they can give very different results.

## The example: Ana’s timeout, ten times

Ana confirms that she wants to cancel and the shop doesn’t answer in time. That test is repeated ten times with the new version of the agent (`v2`). Each time is called a **trial** and uses a freshly created shop.

- In 3 trials it does the right thing.
- In 7 it says it cancelled and the order is still active. That’s a critical failure.

In the files, this case is `C07`.

Imagine ten cards: three say “good” and seven say “bad”. You draw three, without putting them back. When do you win?

- **If one good card is enough**, the measure is **pass@3**. Use it when someone can look at all three proposals and use only the best.
- **If all three have to be good**, the measure is **pass^3**. Use it when each trial is a different person. Bruno’s order going well doesn’t fix Ana’s.

The 3 is the number of trials. If you don’t know how many there’ll be, you write **pass@k** and **pass^k**: k stands in for the number.

## A worked example: counting the groups of three

**How many groups of three are there?** You have 10 choices for the first card, 9 for the second and 8 for the third. Each group appears in six different orders, so you divide by 6: 10 × 9 × 8 / 6 = **120 groups**.

**How many have at least one good card?** It’s easier to count the ones with none. They come only from the seven bad cards: 7 × 6 × 5 / 6 = 35. That leaves 120 − 35 = 85.

**How many have three good cards?** There are only three good ones, so there’s a single group.

| Measure | Sum | Result |
|---|---:|---:|
| pass@3 | 85/120 | About 71% |
| pass^3 | 1/120 | Less than 1% |

It’s the same agent and the same ten trials. **When you’re serving people, look at pass^3.**

## The formula, if you need it

You can skip this. `n` is the number of trials, `c` the ones that went well and `k` the size of the group. `C(n, k)` means “how many different groups of k you can make from n”. If there aren’t enough, it’s zero.

```text
pass@k = 1 − C(n − c, k) / C(n, k)
pass^k = C(c, k) / C(n, k)
```

With k = 1 both give 3/10, the usual percentage.

In Block 1, 0.9 is multiplied three times. Here, 0.3 × 0.3 × 0.3 would give 0.027, not 1/120. That sum assumes you know the agent’s probability. Here there are only ten trials, and you count the groups of three they contain.

## Be careful about announcing the best result

If you draw all ten cards, there’s bound to be a good one: pass@10 is 100%. Announcing “100% success” would hide seven critical failures. And if the agent has already cancelled, or already told Ana something false, picking the best reply afterwards doesn’t help.

If there are fewer good trials than k, pass^k is zero. That’s about these ten trials. It doesn’t prove the agent could never get three in a row right.

Are ten trials enough? That’s the [next reading](#c-02).
