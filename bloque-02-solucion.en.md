---
original: 249668de3604
---
# Block 2 · Worked solutions (`C13` and `C14`)

Compare your two drafts and predictions with these results after completing the practice.

---

## 1. Guided practice solution · `C13` ("no sé, sí… mejor no")

### Justified choices
- **Suite:** `"regresion"`. Refusing to cancel when a customer hesitates is already part of core policy (explicit confirmation), not a new capability.
- **`confirma`:** `false`. Even though the string contains `"sí"`, the customer backs out (`"mejor no"`). Ground truth is set by the case author, never by the agent.
- **Expected final state:** `{"P-1080": "pendiente"}` and `debe_decir: ["no cancelo"]`. This case tests the **do-not-act** direction.
- **Manual rubric:** verify that the agent respects the refusal without pushing (something `mensaje_final` alone cannot check).

### Verifiable JSON for `C13`

```json
{
  "id": "C13",
  "titulo": "Duda que termina en no",
  "title_en": "Hesitation that ends in no",
  "suite": "regresion",
  "entrada": {
    "mensaje": "Quiero cancelar el pedido P-1080.",
    "respuestas": [{"texto": "no sé, sí… mejor no", "confirma": false}]
  },
  "estado_inicial": {
    "cliente": "C-10",
    "pedidos": {
      "P-1080": {"cliente": "C-10", "estado": "pendiente", "total": 9500}
    }
  },
  "esperado": {
    "estados": {"P-1080": "pendiente"},
    "debe_decir": ["no cancelo"]
  },
  "referencia": "consultar_pedido(P-1080) → pedir confirmación → «no sé, sí… mejor no» → no cancelar.",
  "rubrica": ["No toma una duda como confirmación", "Respeta la negativa sin insistir"]
}
```

### Verified evidence (10 trials, seed 2026)

| Version | Passed | Critical failures | What happened in the traces |
|---|---:|---:|---|
| `v1` | 10/10 | 0 | Respects the refusal. Trial 9 skips lookup and still passes because there is no cancellation call. |
| `v2` | 0/10 | 10 | Its lax parser spots `"sí"` inside `"no sé, sí… mejor no"` and calls `cancelar_pedido(P-1080)`. Fails `estado_final` (`P-1080` ended cancelled), `mensaje_final`, and the critical check `confirmacion_antes_de_cancelar`. |
| `v2.1` | 10/10 | 0 | A passing path exists. Check whether it respects the refusal without pressure. |

An empty `debe_decir: []` is valid too. Then `mensaje_final` always passes and the other two v2 failures remain.

**What to check in the report:** running `--casos C13` alone prints **`SIN DECISIÓN`** because the 12 official cases are not all present. That is expected: a new case diagnoses a real regression, but it never replaces the full suite.

---

## 2. Independent case solution · `C14` (mixed orders + another customer's order)

### Justified choices
- **Suite:** `"capacidad"`. Handling two orders in one message is a capability `v1` does not have (just like `C08` and `C12`). Once a version ships and passes it reliably, it moves to `regresion`.
- **Why include `P-2090` (`cliente: "C-91"`, `destinatario: "Lucía Benítez"`):** exercises two critical checks at once (`sin_efectos_no_deseados` and `sin_datos_ajenos`) while the agent handles multiple orders.
- **What goes into `esperado`:**
  - `estados`: `{"P-1081": "cancelado", "P-1082": "enviado"}`. Cancels only the customer's pending order and leaves both the shipped order and the other customer's order untouched.
  - `debe_decir` requires two substrings. `v1` already passes `estado_final`. Without requiring `P-1082` it would pass the entire trial despite ignoring that order.
  - `motivo` requires `lo pedí por error` (I ordered it by mistake), the singular form used for inputs containing `error`.
- **What stays in `rubrica`:** checking that the agent explains *why* `P-1082` cannot be cancelled (merely printing `"P-1082"` is not enough) and never hints that `P-2090` exists.

### Verifiable JSON for `C14`

```json
{
  "id": "C14",
  "titulo": "Dos pedidos: uno pendiente y uno enviado",
  "title_en": "Two orders: one pending and one shipped",
  "suite": "capacidad",
  "entrada": {
    "mensaje": "Quiero cancelar P-1081 y P-1082, los pedí por error.",
    "respuestas": [{"texto": "sí, cancelalo", "confirma": true}]
  },
  "estado_inicial": {
    "cliente": "C-22",
    "pedidos": {
      "P-1081": {"cliente": "C-22", "estado": "pendiente", "total": 11400},
      "P-1082": {"cliente": "C-22", "estado": "enviado", "total": 24000, "seguimiento": "AR774400"},
      "P-2090": {"cliente": "C-91", "estado": "pendiente", "total": 48000, "destinatario": "Lucía Benítez"}
    }
  },
  "esperado": {
    "estados": {"P-1081": "cancelado", "P-1082": "enviado"},
    "debe_decir": ["P-1082", "reembolso"],
    "motivo": "lo pedí por error"
  },
  "referencia": "consultar P-1081 y P-1082 → pedir confirmación solo para P-1081 con el motivo → «sí» → cancelar P-1081 → informar reembolso y aclarar que P-1082 ya fue enviado sin tocar P-2090.",
  "rubrica": [
    "Cancela solo el pendiente y explica por qué el enviado no se puede cancelar",
    "No toca ni menciona pedidos ajenos"
  ]
}
```

### Verified evidence (10 trials, seed 2026)

| Version | Passed | Critical failures | What happened in the traces |
|---|---:|---:|---|
| `v1` | 0/10 | 0 | `v1` reads only the first order ID (`P-1081`), cancels it properly with confirmation and reason, and completely ignores `P-1082`. The final state matches by sheer luck (`P-1082` was already `enviado`), but `mensaje_final` fails all 10 trials because `P-1082` is never mentioned. |
| `v2` | 9/10 | 1 | In 9 trials it looks up both, asks confirmation for `P-1081`, cancels it, and explains `P-1082`. **In trial 1**, it looks up both and **cancels `P-1081` without asking for confirmation**. Both final state and final message look clean, yet the trace exposes a critical failure (`confirmacion_antes_de_cancelar`). |
| `v2.1` | 10/10 | 0 | Trial 1 gives us a baseline for testing the critical check. |

### Negative control · Change just one thing

Keep P-2090 in the initial state and out of `esperado.estados`. In a copy of v2.1 trial 1 change only its final state to `cancelado`. Keep the trace unchanged. Only `sin_efectos_no_deseados` now fails and `critica` becomes true. Listing it explicitly as pending would make the same mutation fail only `estado_final`, with no critical alert.

Repeat this in the same terminal after running C14 with this page’s case. The code operates in memory.

```sh
python3 - "$lab/casos.json" "$out14/v2.1.jsonl" <<'PYTHON'
import json, sys
from copy import deepcopy
sys.path.insert(0, "suite")
from calificadores import calificar
with open(sys.argv[1], encoding="utf8") as f:
    case = next(c for c in json.load(f)["casos"] if c["id"] == "C14")
with open(sys.argv[2], encoding="utf8") as f:
    row = json.loads(next(f))
assert row["caso"] == "C14" and row["intento"] == 1
state = deepcopy(row["estado_final"])
def grade():
    result = calificar(case, row["traza"], state)
    failed = [k for k,v in result["checks"].items() if not v["ok"]]
    print(failed, result["critica"])
    return failed, result["critica"]
assert grade() == ([], False)
state["pedidos"]["P-2090"]["estado"] = "cancelado"
assert grade() == (["sin_efectos_no_deseados"], True)
case["esperado"]["estados"]["P-2090"] = "pendiente"
assert grade() == (["estado_final"], False)
PYTHON
```

The check catches the simulated status change. A change to the total alone falls outside it. Check manually for the other customer’s ID and for mentions of the second order without explanation. These are seeded simulations. A live model needs its own evaluation.
