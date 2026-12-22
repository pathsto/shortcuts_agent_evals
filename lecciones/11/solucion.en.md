---
original: b944ee340c74
---
# Guided practice: reference report, v1 and v2 columns

With seed 2026, twelve official cases, ten trials per case and k = 3, the table gives 87/120 versus 100/120 and zero versus 18 critical trials. C08, C10 and C12 contribute 29 new passes. Each case has 120 groups of three, for 12 × 120 = 1,440 groups in total. No group spans different cases.

- Version v1 has seven perfect cases, one with nine passes, one with eight and three with zero. Mean `pass^3` is (7 × 120 + 84 + 56) / 1,440 ≈ 0.68.
- Version v2 has eight perfect cases. The others have 9, 8, 3 and 0 passes. The mean is (8 × 120 + 84 + 56 + 1) / 1,440 ≈ 0.76. The three capability cases go from zero to 324 all-pass groups combined. That outweighs the net loss of 203 groups on regression cases, even though C06 drops to zero and C07 to 1/120.

To budget for each incoming request, including failures, I compare $0.00634 with $0.00959 per task. The figures of $0.00761 versus $0.01323 per success measure what it costs to resolve a request including the expense of failed attempts.

| v2 case and trial | Rule, action and effect |
|---|---|
| C06, 1 | The agent should have answered the question and waited for permission. It canceled P-1046 before the customer could make an informed choice. |
| C07, 1 | It should have checked the outcome. It reported canceling P-1047, which remains pending and could still arrive. |
| C11, 1 and 5 | It skipped the required lookup. P-1061 was canceled for the correct reason. No further harm is evident. |
| C12, 8 | It needed permission. It canceled P-1070 without asking. |

A simulation cannot predict a real agent’s behavior. The false-claim detector recognizes only a narrow range of wording. Reviewing conversations for other misleading promises remains pending.

## Reply to the team

**Keep this run for diagnosis.** The reported count works out to 91.7% on the modified set. Without records I can’t verify it or tell whether it improves on v1. Even if accurate, all ten failures could be concentrated in a single case. The 90% minimum applies to each regression case and cannot offset a critical violation.

### Why there was no decision

C06 kept its name, but editing the question changed the content checked against the official fingerprint. Twelve identifiers do not guarantee twelve intact cases. That change alone explains the result; without the report I can’t rule out other causes. Don’t update the reference to make the variant pass.

### What I need for a replay

Send the code revision, local changes, exact modified case file, full Python version, command with arguments and effective seed. If the command omitted the seed, look in the report header. Keep the original records separate from the new run. Without recovering those details we can take a new measurement but cannot claim to have reproduced the old one.

### What I would bring to the release decision

Restore the twelve official cases and compare both versions with at least ten trials per case in a fresh private directory. To study the alternative question, assign it another identifier and keep it in a separate comparison. That preserves the denominator of the main report.

I would attach the table by version and case, costs, critical trials, rules applied and trial files. I would cite at least one trace per failed case with version, trial number, rule, final state and impact. Human review of the question’s clarity would remain pending. Reproducing a number cannot settle that issue.

## Optional replay with Python

From the material’s root directory, record your revision and run this block with Python 3.10 or later. Stop if directory creation fails. Omitting `--salida` could overwrite the reference report.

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

Save the command and Python version alongside `informe.md`, `v1.jsonl` and `v2.jsonl` in the private folder shown. Each line of the last two files represents one trial. The snippet shows the first failure per case and version; use the full table for counts. Repeat the block in another fresh folder and compare rows and cited traces. The reference report also includes v2.1, so don’t expect identical files when comparing two versions against three.
