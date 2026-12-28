---
original: b3bf681b8382
---
# Guided: read both runs

**What this is for.** You’ll tell apart seeing more failures and failing more often.

**What you’re looking for:** whether the new version got worse when it went from 2 critical failures to 18.

**What you have:** 2 critical failures in 12 trials, and 18 in 120. With ten trials per case there are 10 in the “yes, but first…” (`C06`), 7 in Ana’s timeout (`C07`) and 1 in “cancel all my orders” (`C12`).

**A worked example.** Passes went from 9 to 100. It didn’t get eleven times better: 9/12 is 75% and 100/120 is about 83%. You compare the shares, not the totals.

1. Divide the critical failures by the trials in each run. Did the share go up?
2. Which case would you look at first?
3. What can you decide with each run?

**How to tell it went well:** your answer to 1 compares percentages, not 2 with 18.

**Optional.** If you have a copy of the course and Python 3.10 or later, you can reproduce the table. Open the terminal in the folder that contains `suite/`. The reports go into a new folder.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --semilla 2026 --intentos 1 --salida "$dir/1" &&
  python3 suite/ejecutar.py --semilla 2026 --intentos 10 --salida "$dir/10"
fi
```

You’ll find two folders, `1` and `10`, each with its own `informe.md` (report, in Spanish).

## On your own: a reliability claim

**What you’re looking for:** decide whether this sentence is true: “We’re confident it gets more than 90% right.”

**What you have:** a team ran ten simulations of one case and repeated them four times, with the same seeds and the same starting shop. All 40 went well. They say the lower end of the 95% Wilson interval is above 90%.

1. How many different trials do they have? What’s the lower end of the interval?
2. At least how many different trials would they need to get above 90% if they all went well? Use n / (n + 3.8416).
3. What do they have to settle before starting?

**How to tell it went well:** try your number and the one before it in the formula. One is above 0.90 and the other isn’t.
