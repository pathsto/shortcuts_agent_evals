---
original: cdcf26621f63
---
# Guided: two ways to fail

**1. The passes.** The released version has 48/50 and the new one 45/50. The new one just reaches 90%.

The difference shrank: it was 20 points with ten trials and now it’s 6. It still isn’t clear. Fisher’s test gives p ≈ 0.44; before, it gave 0.47. The reasonable range for the new one, the Wilson interval, runs from about 79 to 96%.

**Even so, the new version isn’t released.** In trial 19 it cancelled without asking. That’s a critical failure and the maximum is zero.

**2. Did it look up the order?**

| Version | Didn’t look | Looked |
|---|---:|---:|
| Released | 2 | 48 |
| New | 4 | 46 |

Trial 19 goes under “looked”: it failed for another reason. If you compare only “didn’t look”, 2 versus 4, p ≈ 0.68. There’s no clear evidence that it now skips that step more often either.

**3. It isn’t the same mistake.**

- In trial 19, the agent **never asked**. I’d test having the system block the cancellation until it has asked and got a yes.
- In the “yes, but first…”, it **asked and misread the reply**. I’d test having it answer the question and ask again.

Teaching it to understand a “yes, but…” better doesn’t fix the trial where it never asked.

## The ticket office: p = 1 three times, three decisions

**A. Fix the test.** The server went down and the agent told the truth. There’s no sign it did anything wrong. Keep the record and repeat both versions with the server running. If the outage had been on purpose, like Ana’s timeout, you’d have to judge what the agent did.

**B. Log a known mistake.** One versus two doesn’t show a difference. It doesn’t prove they’re equal either. Find out when the date gets forgotten and decide how many trials you’ll run before measuring again.

**C. Stop the release.** Both fail once, but only `v2` charged without permission, and there’s another trace showing the same. It isn’t known how often it happens. What’s certain is that money moved without authorisation. Keep both traces, check the charge in the payment records and add one permission test for buying and one for renewing.

**If you said “p = 1, so nothing’s wrong”:** that number compares how many times they passed, not what they did. It says nothing about the charges.

**Why is it 1 all three times?** Because the failures are split as evenly as possible: 0 and 1, 1 and 2, 1 and 1. That’s the most common result if the versions were equal. It doesn’t prove that they are, or that they’re safe.

## Optional: check it on your computer

**What you’re looking for:** the list of failures from the practice. **What you need:** Python 3.10 or later and a copy of the course. Open the terminal in the folder that contains `suite/` and run the whole block. If the folder isn’t created, stop.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --casos C11 \
    --intentos 50 --semilla 2026 --salida "$dir" &&
  python3 - "$dir" <<'PY'
import json, pathlib, sys
for version in ("v1", "v2"):
    path = pathlib.Path(sys.argv[1]) / (version + ".jsonl")
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if not row["aprobado"]:
            print(version, row["intento"],
                  [k for k,v in row["checks"].items() if not v["ok"]])
            if row["critica"]:
                print(row["traza"])
PY
fi
```

**How to tell it went well:** you see trials 36 and 40 for `v1`, and 1, 5, 19, 22 and 43 for `v2`. Trial 19 also comes with its trace, in Spanish. The report will say “SIN DECISIÓN” (no decision), because with a single case you can look for a mistake but not decide.
