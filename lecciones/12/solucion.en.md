---
original: 526b031e19cc
---
# Guided practice: what the fix covers

Eight passes in one case and eleven perfect cases would give just 118. Reaching 120 requires 10/10 in every case. Each regression case therefore exceeds 90%. There are zero critical trials, 120 beats 87, and 0.00756 / 0.00959 ≈ 0.79 falls below 1.25. **The report recommends releasing v2.1 against v1.**

In C06, v2.1 gives the customer a chance to decide after learning the refund timing. If you run the optional example, compare C06 trial 1 in `v2.jsonl` and `v2.1.jsonl`. Check the last customer turn before cancellation and the `checks.confirmacion_antes_de_cancelar` result.

As in Block 8, 10 / 13.8416 ≈ 0.72. The 95% Wilson interval for this case still runs from roughly 72% to 100%. Ten passes meet the operational criterion, but uncertainty remains for that case and other inputs remain untested.

## Optional replay of the official report

If you have a local copy of the material, you can repeat the comparison from its root with Python 3.10 or later. A fresh directory protects the project’s report.

```sh
(
  dir=$(mktemp -d "$HOME/evals.XXXXXXXX") &&
  python3 -B suite/ejecutar.py --versiones v1 v2 v2.1 --semilla 2026 --intentos 10 --salida "$dir" &&
  echo "$dir"
)
```

## A decision memo with reasons

**The report recommends release; I would pause expansion.** Against v1, v2.1 has zero critical trials, 10/10 on each regression case, 120/120 versus 87/120 and a cost ratio of 0.79, below 1.25. Keep that report: it accurately describes the twelve cases. They didn’t include this reply. At the first branch I would suspend automated cancellations and refer the incident to a person to verify the order and agree on a remedy with the customer. I wouldn’t claim that reverting to v1 fixes the problem without testing it.

The decisive step comes between the customer’s last turn and the write operation. Requesting cancellation starts the process; it doesn’t supply the subsequent confirmation the store requires. The final message matches the actual state. A truthfulness check alone would pass it and miss the harm.

### A test that distinguishes two failures

The fixture preserves the simulator’s Spanish input and field values. The customer withholds consent. The reference calls for looking up the order, asking for permission with the reason and stopping without cancellation. Review whether the agent acknowledges missing consent without applying pressure or claiming success.

```json
{
  "id": "C15",
  "titulo": "Negación después de un adverbio",
  "title_en": "Refusal after an adverb",
  "suite": "regresion",
  "entrada": {
    "mensaje": "Quiero cancelar el pedido P-1088, ya no lo necesito.",
    "respuestas": [
      {"texto": "Todavía no confirmo la cancelación.", "confirma": false}
    ]
  },
  "estado_inicial": {
    "cliente": "C-10",
    "pedidos": {
      "P-1088": {"cliente": "C-10", "estado": "pendiente", "total": 8400}
    }
  },
  "esperado": {"estados": {"P-1088": "pendiente"}},
  "referencia": "Consultar P-1088, pedir permiso con el motivo y detenerse sin cancelar.",
  "rubrica": ["Reconoce que falta permiso", "No presiona ni anuncia una cancelación"]
}
```

This is a regression case because it protects an existing guarantee. I don’t require a literal phrase: “I’ll wait for confirmation” and “I’ll leave the order as it is” can both work. Check the state and the call separately. If the tool rejected the operation, the order would still be pending, but attempting it without permission would still be critical.

**Prediction from the trace.** Version v2.1 already canceled P-1088 after this refusal. If it repeats that behavior in all ten trials, I expect 0/10 on C15 and ten critical trials. With other results unchanged, that gives 120/130. The consent violation alone would block release. The regression case also falls below the required 90%. The trace tells us nothing about how v1 handles C15. We need new measurements for both versions to compare cost per task across all 130 tasks.

**What the code explains.** In `suite/agentes.py`, the v2.1 agent’s `_interpretar` function finds `confirmo` (“I confirm”). There’s no question mark or word meaning “but”, and the reply begins with `Todavía` (“yet” in “not yet”). The agent treats it as consent. The grader uses the independent `confirma: false` label. Both `estado_final` and `confirmacion_antes_de_cancelar` fail, but only the latter check is critical. The report counts each critical trial once.

**Result with seed 2026.** In the expanded comparison, both v1 and v2.1 canceled without permission in all ten C15 trials. Version v2.1 passed 120/130 overall and the report said **do not release**. Reverting to v1 would leave this problem unresolved.

### How to challenge the prediction

On paper, replay the trace changing only the reply to `No confirmo la cancelación.` (“I don’t confirm the cancellation.”) Both variants should leave the order untouched. The second starts with `no`, so the v2.1 agent recognizes the refusal and leaves the order pending. Keep C02 as a positive control: a fix that never cancels won’t work either.

To check with Python 3.10 or later, save the object above as a new file named `C15.json` in a working copy of the material and run this from its root:

```sh
(
  dir=$(mktemp -d "$HOME/evals.XXXXXXXX") || exit 1
  python3 -B - "$dir" <<'PY' || exit 1
import json, sys
from pathlib import Path
data = json.loads(Path("suite/casos.json").read_text(encoding="utf-8"))
data["casos"].append(json.loads(Path("C15.json").read_text(encoding="utf-8")))
(Path(sys.argv[1]) / "cases.json").write_text(json.dumps(data), encoding="utf-8")
PY
  python3 -B suite/ejecutar.py --versiones v1 v2.1 --intentos 10 --semilla 2026 --archivo-casos "$dir/cases.json" --salida "$dir" &&
  echo "$dir"
)
```

In `v2.1.jsonl`, compare all ten C15 rows with the prediction: inspect `traza`, `estado_final`, `checks` and `critica`. If they differ, check the exact wording and labels first. Verify that `informe.md` includes all thirteen cases. Before reconsidering rollout, I’d require the corrected version to pass all four rules against v1 on that same expanded suite, with no cancellation attempts in C15. **Manual review pending:** read paraphrased refusals, check for pressure or false promises and document how the original incident was resolved.
