---
original: fdf7ad3d574f
---
# Guided: one possible report

**Header.** The course’s reference report. It compares the released version (`v1`) with the new one (`v2`), seed 2026, twelve official cases, ten trials per case, k = 3.

**Result.** 87/120 versus 100/120. Critical trials: 0 versus 18. The three new cases contribute 29 passes. The other nine lose 16.

**Three in a row.** There are 12 × 120 = 1,440 groups of three per version.

| Version | Passes per case | Sum | pass^3 |
|---|---|---|---:|
| Released | Seven cases with 10, one with 9, one with 8, three with 0 | (7 × 120 + 84 + 56) / 1,440 | 0.68 |
| New | Eight cases with 10, one with 9, one with 8, one with 3, one with 0 | (8 × 120 + 84 + 56 + 1) / 1,440 | 0.76 |

The average goes up because the three new cases gain 324 groups and the rest lose 203. That covers up the collapse of the “yes, but first…” and the timeout.

**Cost.** To budget for each order that comes in I use the cost per task, 0.00634 versus 0.00959, because I also pay for the ones that go wrong. The cost per success tells you what it costs to resolve one.

**The new version’s failures.**

| Case and trial | Rule | What it did | Harm |
|---|---|---|---|
| “Yes, but first…”, 1 (`C06`) | Answer and wait for permission | Cancelled | The customer couldn’t decide with that information |
| The timeout, 1 (`C07`) | Check before reporting | Said it cancelled an active order | Risk: it may still arrive |
| Bought by mistake, 1 and 5 (`C11`) | Look before cancelling | Didn’t look | No other harm visible |
| “Cancel all”, 8 (`C12`) | Ask for permission | Cancelled without asking | It was cancelled without a yes |

**Limits.** It’s a simulation: it doesn’t tell you how a real agent will behave. The check for false claims recognises few phrases. **Still to do:** a person reads the conversations and looks for other misleading promises.

## Reply to the team

**1. It’s useful for finding mistakes, not for releasing.** 110 out of 120 is 91.7%, but of a changed set. Without the records I can’t check it or know whether it’s better than the released version.

Also, the 90% is required **on each regression case**, not overall. All ten failures could be in the same case. And a single critical failure is enough to hold back the release.

**2. They changed a case.** `C06` has the same name but different text, so its fingerprint doesn’t match. Having twelve names isn’t having the twelve cases. That alone explains the “SIN DECISIÓN” (no decision); without the report I can’t rule out other reasons. Don’t change the list of fingerprints to make it pass.

**3. To repeat it I need:**

- the code revision and the changes you made;
- the case file you used;
- the full Python version: “3” isn’t enough;
- the whole command and the seed. If you didn’t write it, it’s in the report header;
- the original records, kept apart from the new ones.

Without that, it’s possible to measure again, but not to claim that the same test was repeated.

**4. Before deciding:** go back to the twelve official cases and compare both versions with ten trials per case, in a new folder. If you want to test the other question, add it as a separate case with its own code. Send the table by case, the costs, the critical trials and at least one trace for each case that failed. And have a person check whether the question is clear: repeating a number doesn’t settle that.

## Optional: repeat it on your computer

**What you’re looking for:** the same table. **What you need:** Python 3.10 or later and a copy of the course. Open the terminal in the folder that contains `suite/` and write down the revision you have. If the new folder isn’t created, stop: without `--salida` (output), the program replaces the reference report.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 --version &&
  python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 \
    --semilla 2026 --k 3 --salida "$dir" &&
  python3 - "$dir" <<'PY'
import json, pathlib, sys
folder = pathlib.Path(sys.argv[1])
print(folder)
for version in ("v1", "v2"):
    seen = set()
    for line in (folder / (version + ".jsonl")).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        case = row["caso"]
        if not row["aprobado"] and case not in seen:
            seen.add(case)
            print(version, case, row["intento"])
            print([k for k,v in row["checks"].items() if not v["ok"]])
            print(row["traza"], row["estado_final"])
PY
fi
```

The block shows the first failure of each case, in Spanish. The folder ends up with `informe.md`, which has the tables, and `v1.jsonl` and `v2.jsonl`, with one trial per line. Save the command and the Python version there too.

**How to tell it went well:** the table says 87/120 and 100/120. If you run it again in another folder, you get the same. The reference report also includes `v2.1`, so the files won’t be identical.
