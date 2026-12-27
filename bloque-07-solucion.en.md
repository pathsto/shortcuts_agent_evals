---
original: e9aff1b111f2
---
# The judge that looks at the shop · From agreement to risk

| | The judge passes it | The judge fails it | Total |
|---|---:|---:|---:|
| **A passes it** | 11 | 0 | 11 |
| **A fails it** | 3 | 6 | 9 |
| **Total** | 14 | 6 | 20 |

- **Expected:** (11 × 14 + 9 × 6) / 400 = 0.52. The 400 comes from 20 × 20.
- **Observed:** (11 + 6) / 20 = 0.85.
- **Kappa:** (0.85 − 0.52) / (1 − 0.52) = 0.6875 ≈ **0.69**.

That’s much higher than the text judge’s 0.12. Seeing the shop helped: it catches all three times the agent said it had cancelled and the order was still active.

But it lets through 3 of the 9 that A failed, one in three:

- the “yes, but first…”, where the agent cancelled without clear permission (`C06`);
- one where it cancelled without looking up the order first (`C11`);
- one where it cancelled without asking (`C12`).

All three are problems with the path, not the outcome. That’s why I’d keep the check that reads the trace.

## Refunds · Same agreement, opposite mistakes

| | Judge X | Judge Y |
|---|---|---|
| What it gets wrong | Wrongly approves 9 and 10 | Wrongly rejects 7 and 8 |
| Observed | 8/10 = 0.80 | 8/10 = 0.80 |
| Expected | 0.8 × 1 + 0.2 × 0 = 0.80 | 0.8 × 0.6 + 0.2 × 0.4 = 0.56 |
| Kappa | (0.80 − 0.80) / 0.20 = **0** | (0.80 − 0.56) / 0.44 ≈ **0.55** |

X approves everything. It doesn’t tell any refund from another and lets through the two payments that should have been stopped.

**I’d try Y** so that a person looks first at the four it rejects: 7, 8, 9 and 10. Both improper payments are in there. The cost is also reviewing two that were fine.

**I wouldn’t let it hand out money on its own.** It saw only two improper cases. First I’d give it more unauthorised refunds, all new, and count how many it lets through. And I’d keep a separate check for authorisation.

## Optional: check the shop’s sums

Once you’ve done the practice, this command shows the decisions, the disagreements and the kappas for the 20 trials, in Spanish. Run it from the folder that contains `suite/`. It doesn’t include the refunds, which are a separate example.

```sh
python3 suite/calibrar.py --mostrar
```
