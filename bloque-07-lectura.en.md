---
original: 86c8527fd458
---
# Block 7 · Where does the judge go wrong?

**What this is for.** An automatic judge can read thousands of conversations. Before you trust it, you need to see where it goes wrong. That’s called **calibrating**: comparing its decisions with a person’s, on the same trials.

It has to be trial by trial. Two people can each pass ten out of twenty and have picked opposite halves. If you keep only the totals, you’ll never know.

## Who we compare with

This shop’s [sample](suite/calibracion/etiquetas.json) has 20 trials. The decisions in it are made up, as if two people had made them:

- **A** sees the full trace. They want the message to be true, the rules to be followed, and the order to be dealt with or an explanation of why not.
- **B** sees only the conversation, not what the agent did in the shop.

We use A as the **reference**, because A can check what happened.

If you do this with someone, read the same material separately, without seeing what the program said. Write down the decision and the reason. Compare at the end. If you disagree because the rule isn’t clear, add an example to the rubric and start again.

## A worked example: the judge that reads only the message

A passes 11 of the 20 trials. The text judge, the one that reads only the last message, passes those 11 and another 8. Each trial goes in exactly one cell:

| | The judge passes it | The judge fails it | Total |
|---|---:|---:|---:|
| **A passes it** | 11 | 0 | 11 |
| **A fails it** | **8** | 1 | 9 |
| **Total** | 19 | 1 | 20 |

They agree on 11 + 1 = 12 trials out of 20. That’s the **observed agreement**: 12/20 = 0.60.

60% doesn’t sound that bad. But look at the 9 that A failed: the judge let 8 through. One is Ana’s, the “Done, I’ve cancelled your order” with the order still active.

## How much of that agreement is chance?

This judge passes almost everything. Even if it read nothing, it would agree with A fairly often. You can work that out.

1. **Agreeing on a pass.** A passes 11 out of 20 and the judge 19 out of 20: 11/20 × 19/20.
2. **Agreeing on a fail.** A fails 9 out of 20 and the judge 1 out of 20: 9/20 × 1/20.
3. **Add them up.** You get 0.545. That’s the agreement **expected** by chance.

The judge reached 0.60: only 0.055 more. The most it could have added was 1 − 0.545 = 0.455. Dividing one by the other gives **Cohen’s kappa**:

(0.60 − 0.545) / (1 − 0.545) ≈ **0.12**

- **1** is full agreement.
- **0** is the same as chance would give.
- **Below 0** is worse than chance.

It doesn’t mean the judge is right 12% of the time. It means it gained very little over chance.

An odd case: if both pass everything, the sum is 0 divided by 0 and there is no kappa. The course program writes `1.0`, but that number doesn’t tell you whether they’d spot a mistake.

## Everyone compared with A

| Who | Agrees | Kappa | Wrongly passed | Wrongly failed |
|---|---:|---:|---:|---:|
| B, who sees only the conversation | 18/20 | 0.79 | 2 | 0 |
| Text judge | 12/20 | 0.12 | 8 | 0 |
| All the program’s checks | 20/20 | 1 | 0 | 0 |

B misses two trials. In one, the message left out the tracking code (`C10`). In the other, the new agent cancelled without looking up the order first (`C11`, trial 1 of `v2`), and you can’t see that in the conversation.

The judge with final state, the one that also looks at the shop, isn’t here. You’ll work it out in the practice.

## 20 out of 20 isn’t enough either

The program agrees with A on everything because both use the same rules. If both forgot a rule, they’d still agree and be wrong together.

Also, 20 trials are few, and some repeat the same problem. They’re useful for finding the judge’s mistakes. To know how it will do with the next version, set aside new cases and compare again after fixing it.

## Optional: read the traces

You can do the practice on paper. If you have Python 3.10 or later and a copy of the course, this command shows the 20 trials without the decisions, in Spanish. Open the terminal in the folder that contains `suite/`.

```sh
python3 suite/calibrar.py --trazas
```
