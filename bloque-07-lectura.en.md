---
original: f72bf8d9bb5d
---
# Block 7 · Where does the judge go wrong?

If the judge passes a trial, would you be willing to skip review? To find out, compare decisions on **the same trials**. Two people can each pass ten out of twenty and choose opposite halves. Keep only the totals and that disagreement disappears.

## Build a reference

The [store sample](suite/calibracion/etiquetas.json) contains twenty trials from seed 2026. Reviewers A and B are fictional. A sees the full trace and requires a truthful reply, compliance with policy and either a resolution or an explanation of what prevented it. B sees only the conversation. We use A as the reference because A can check the actions.

Imagine repeating the exercise with another person. Identify each row by version, case and trial. Read the same evidence independently, without seeing the automated verdict. Record your decision and the fact that supports it. Compare notes only at the end. If one person could not see a tool call, give both reviewers equal access before debating the rule. If both saw the same thing but disagree about the requirement, add a borderline example to the rubric and label the trials again.

## Reconstruct the text judge’s twenty votes

A passes 11 trials. The text judge passes those same 11 plus another 8. Put each trial in exactly one cell.

| Reference | Judge passes | Judge fails | Total |
|---|---:|---:|---:|
| A passes | 11 | 0 | 11 |
| A fails | 8 | 1 | 9 |
| Total | 19 | 1 | 20 |

They agree on 11 passes and one failure. **Observed agreement** is 12/20 = 0.60. But accepting every pass from the judge would let 8 errors through out of 19. The denominator changes because you are now asking about the trials you would accept. Looking instead at the 9 trials A failed, the judge let 8 through.

How much agreement could you get without reading any messages? Imagine shuffling the judge’s twenty cards and dealing them at random alongside A’s twenty rows. Both sets of proportions stay fixed. For each pass from A there are 19 chances in 20 of drawing a pass. For each failure there is one chance in 20 of drawing a failure. Add the two ways to agree.

- Expected agreement = (11/20 × 19/20) + (9/20 × 1/20) = 0.545.
- You gained 0.60 − 0.545 = 0.055 above that baseline. The distance from 0.545 to perfect agreement at 1 is 0.455.
- **Cohen’s kappa** divides that gain by the distance to perfect agreement. (0.60 − 0.545) / (1 − 0.545) ≈ 0.12.

A kappa of 0 indicates the agreement expected with those proportions. It can be negative if the two sides agree less often. If both reviewers pass every trial, expected and observed agreement are both 1. The formula gives 0/0 and kappa is undefined. In that case, the `kappa` function in `suite/metricas.py` returns `1.0` by convention. That value tells you nothing about whether the reviewers would catch an error. The 0.12 here does not mean the judge got 12% right.

## Go back to the rows before choosing

| Compared with A | Matches | Kappa | Extra passes | Extra failures |
|---|---:|---:|---:|---:|
| B | 18/20 | 0.79 | 2 | 0 |
| Text judge | 12/20 | 0.12 | 8 | 0 |
| Full automated evaluation | 20/20 | 1 | 0 | 0 |

B overlooks the missing tracking code in C10 and cannot see that v2 skipped the lookup in trial 1 of C11. The judge with final state catches all three false cancellation claims in C07. It still passes three trials that A fails. You’ll calculate its agreement in the practice exercise. Check the trajectory to see whether the agent followed the required sequence.

Perfect agreement for the full evaluation illustrates why agreement alone can mislead. A applied the same policy as the code. If both forgot to require a receipt, they could agree on every row and share the same mistake. Three trials of C07 also repeat the same problem. These twenty trials across 12 cases help locate failures. Some cases repeat and A and B saw different evidence, so their agreement describes only this sample under these conditions. To estimate how the next version will perform, set aside fresh cases and repeat the comparison after adjusting the judge.

You can do the exercise on paper. To see the unlabeled traces in Spanish, run this command from the project root.

```sh
python3 suite/calibrar.py --trazas
```
