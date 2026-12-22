---
original: a0c78b40ae5a
---
# Guided practice: compare the runs

Use the table above. For each row, divide v2’s critical failures by its total attempts. Did the proportion increase when the count went from 2 to 18? Record which case you’d investigate first and what decision each run allows.

If you have the course files and Python 3.10 or later, you can reproduce the table from the course repository root. The reports go into new directories outside the reference results.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --semilla 2026 --intentos 1 --salida "$dir/1" &&
  python3 suite/ejecutar.py --semilla 2026 --intentos 10 --salida "$dir/10"
fi
```

## On your own: a reliability claim

A team repeats the same batch of ten simulations of one case four times with identical seeds and initial states. Every attempt passes. They want to claim that the lower bound of the 95% Wilson interval exceeds 90%. Audit the claim. Design a fresh batch in advance with the fewest attempts that would clear that threshold if all passed.
