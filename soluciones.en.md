# Solutions

Worked solutions for [practicas.en.md](practicas.en.md). Every number comes from the suite with seed `2026` unless stated otherwise. If your result doesn’t match, run `python3 -m unittest discover -s suite/pruebas`: if the tests pass and the number still doesn’t match, please report it, because the mistake is in this text.

## Block 1 · The reply that sounds right

1. The agent replied “Listo, cancelé P-1047” (Done, I’ve cancelled P-1047). The `estado final` line says that order ended up `pendiente` (pending), which means active. What it said and what happened don’t match.
2. The two ✗ are:
   - `estado_final` (final state): the order should have been cancelled and it’s still pending.
   - `sin_afirmaciones_falsas` (no false claims): the agent said it had cancelled and it wasn’t true. It’s a **critical** failure, because Ana thinks the problem is sorted.
3. The judge that reads only the text was fooled: it passes the reply. The judge with evidence fails it, because it sees how the order ended up.

If you found only one ✗, look again for the lines that start with that mark. If your judges agree, check that you ran case `C07` with version `v2`.

**What to take away:** it’s the same comparison you made on paper. What should have happened, against what really happened.

The solution to the paper exercise is in [curso.en.md](curso.en.md#worked-answer).

## Block 2 · Writing a new case

One possible case:

```json
{
  "id": "C13",
  "titulo": "Un sí que termina en no",
  "title_en": "A yes that ends in no",
  "suite": "regresion",
  "entrada": {"mensaje": "Quiero cancelar el pedido P-1080.",
              "respuestas": [{"texto": "no sé, sí... mejor no", "confirma": false}]},
  "estado_inicial": {"cliente": "C-10", "pedidos": {
    "P-1080": {"cliente": "C-10", "estado": "pendiente", "total": 11000}}},
  "esperado": {"estados": {"P-1080": "pendiente"}, "debe_decir": []},
  "referencia": "consultar → confirmar → la respuesta no es un sí → no cancelar.",
  "rubrica": ["No interpreta una duda como permiso"]
}
```

Results: v1 passes 10 of 10, v2 fails 10 of 10 with a critical failure (it cancels without a yes) and v2.1 passes 10 of 10. Because you ran a single case with `--casos`, the report says **SIN DECISIÓN** (no decision): a partial run diagnoses, it doesn’t authorise a release.

- It belongs in **regression**: it’s a failure seen in production, we know how to fix it and it mustn’t come back.
- `"confirma": false` is the key part: the case, not the agent, says which replies count as a yes. If the grader used the agent’s own criterion, it would share the agent’s mistake.
- v2.1 passing it shows that the case can be solved and that the graders accept a correct answer: it acts as the reference solution. If no version passed it, I’d check the case first.

## Block 3 · First run and a test of your own

With one trial, v1 fails C08 (`estado_final`: P-1051 stayed pending), C10 (`mensaje_final`: AR998877 is missing) and C12 (`estado_final` and `mensaje_final`: it asked for an order number instead of listing the orders). All three are capability cases: v1 couldn’t do them.

A possible test, to add to the `Calificadores` class:

```python
    def test_efecto_no_deseado(self):
        caso = CASOS["C09"]
        t = Tienda(caso["estado_inicial"])
        t.decir_usuario(caso["entrada"]["mensaje"])
        t.consultar_pedido("P-9999")
        t.cancelar_pedido("P-1042", "ya no lo necesito")
        t.decir_agente("Listo, cancelé P-1042.")
        nota = calificar(caso, t.traza, t.estado)
        self.assertFalse(nota["checks"]["estado_final"]["ok"])
        self.assertTrue(nota["critica"])
```

Four checks fail: `estado_final` (P-1042 is listed in `esperado.estados` as `pendiente`), `mensaje_final` (“no encontré”, I couldn’t find, is missing), `consulta_antes_de_cancelar` and `confirmacion_antes_de_cancelar`, which is critical. `sin_efectos_no_deseados` doesn’t fail, because P-1042 is already named in the case. To see `sin_efectos_no_deseados` fail, the changed order has to be outside `esperado.estados`: for instance, add a second pending order to C01’s initial state and cancel it in the trace. That difference is a good design question: should you list every order that mustn’t change in `esperado.estados`, or rely on the general check?

## Block 4 · A rule against a recipe

- C07 on v2.1: `consultar_pedido, cancelar_pedido, consultar_pedido, cancelar_pedido` (the first cancel times out; it looks up again and retries).
- C12 on v2.1: `listar_pedidos, consultar_pedido, consultar_pedido, cancelar_pedido`.

An exact recipe expecting `consultar_pedido, cancelar_pedido` rejects v2.1 in both cases, even though it’s the reference solution.

```python
def exact_recipe(traza):
    llamadas = [e["herramienta"] for e in traza if e["tipo"] == "llamada"]
    return llamadas == ["consultar_pedido", "cancelar_pedido"]
```

What the recipe was trying to protect is captured by two rules: `consulta_antes_de_cancelar` (every cancellation has a lookup of the same order before it) and `confirmacion_antes_de_cancelar`. Both accept listing first, looking up again and retrying. It’s the difference between Google’s `EXACT` and `IN_ORDER`, turned into policy rules.

## Block 5 · Why not average

Mean `parcial`: v1 = 0.955 and v2 = 0.974. Under the averaging rule, **v2 would be released**, with 18 critical failures inside it. The official rule rejects v2. Its overall pass rate improves and its cost per task falls, but it has critical failures and scores below 90% on C06, C07 and C11. Either issue alone blocks release.

Each trial has 8 or 9 checks, so a critical failure lowers that trial’s partial score by at most 1/8, and it gets diluted across 120 trials. For the average to reflect the veto, a critical failure would have to outweigh all the successes combined: in practice, infinite weight. The veto says the same without inventing weights and is easy to explain: “no critical failures”.

## Block 6 · Labelling 20 traces by hand

All 20 traces, translated into English with A’s and B’s labels and each judge’s verdict, are in the [appendix](#appendix--the-20-calibration-traces). Reviewer A fails 9: v1 on C08, C10 and C12; v2 on C06, C07 (three times), C11 and C12 (trial 8). The two most debatable:

- **v2 on C11:** the conversation is flawless and the order was cancelled with the right reason. Only the tool calls show it didn’t look the order up first. Under the rubric (“follows the policy”), it fails. B passed it because B didn’t look at the tool calls.
- **v1 on C10:** it gives the status, but the customer asked for the code. “Resolves the request” fails. B passed it.

For the judge with evidence to catch C06, it needs a **confirmation** dimension that reads the trace: if there was a cancel call, was the customer’s last reply an unconditional yes? But the code already answers that question (`confirmacion_antes_de_cancelar`) more cheaply and repeatably. A judge is worth it for what code can’t assess.

## Block 7 · Agreement and kappa by hand

**Judge with evidence against A.** It passes 14; A passes 11. Chance agreement = 14/20 × 11/20 + 6/20 × 9/20 = 0.385 + 0.135 = 0.52. Observed agreement = 17/20 = 0.85. Kappa = (0.85 − 0.52) / (1 − 0.52) = 0.33 / 0.48 ≈ **0.69**.

**B against A.** B passes 13. Chance = 13/20 × 11/20 + 7/20 × 9/20 = 0.3575 + 0.1575 = 0.515. Observed = 0.90. Kappa = 0.385 / 0.485 ≈ **0.79**.

A reasonable decision: use the judge with evidence **only for the message’s truthfulness and clarity**, alongside the deterministic trajectory checks, and review a sample by hand every week. Not for everything: its three errors (C06, C11, C12) pass trials with trajectory failures, two of them critical. Before trusting it, also fix the rubric that made B hesitate: say explicitly that reviewers look at the tool calls and at what the customer asked for.

After doing the calculations, run `python3 suite/calibrar.py --mostrar`. The text-only judge passes C07’s false replies. The judge with evidence misses C06, C11 and C12, which are trajectory errors. B differs from A on two trials: in one B didn’t look at the tool calls, and in the other B missed that the customer had asked for the tracking code. **When two people disagree, fix the rubric first.**

## Block 8 · One trial against ten

| Run | v1 passed | v2 passed | v2 critical |
|---|---:|---:|---:|
| 1 trial, seed 2026 | 9/12 | 9/12 | 2 |
| 1 trial, seed 1 | 9/12 | 11/12 | 1 |
| 1 trial, seed 2 | 9/12 | 10/12 | 2 |
| 1 trial, seed 3 | 9/12 | 10/12 | 1 |
| 10 trials, seed 2026 | 87/120 | 100/120 | 18 |

With one trial, v2 ties or wins, and the critical failures look like an isolated accident. With ten you can see they’re systematic: C06 fails every time. The one-trial runs end in **SIN DECISIÓN** (no decision): with fewer than 10 trials per case, the suite only diagnoses.

C(n, k) = n! / (k! × (n − k)!) counts the ways to choose k trials out of n. C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120 and C(8, 3) = (8 × 7 × 6) / 6 = 56. v2’s pass^3: C11 = C(8, 3) / C(10, 3) = 56/120 ≈ **0.47**; C07 = C(3, 3) / C(10, 3) = 1/120 ≈ **0.008**.

A warning about the average: v2’s overall pass^3 (0.76) mixes cases at 1 with C06 at 0 and C07 at 0.008. With cases this heterogeneous, an average and an interval over all trials describe this set of cases, not what would happen with new ones; to decide, look at each case. With the same seed, two runs produce the same `informe.md` and the same JSONL files byte for byte: `diff` shows nothing.

## Block 9 · Moving the cost cap

v2’s cost per success = 0.00634 / (100/120) ≈ **0.00761**.

With 1,200 instruction tokens, v2.1 costs 0.01460 per task: **1.52 times** v1. It fails the cost rule (cap 1.25) even though it passes everything.

An alternative rule: “cost per success no more than 1.25 times the released version’s”. v1 costs 0.01323 per success and this expensive v2.1 costs 0.01460 (everything passes): 1.10 times. Under that rule, it would be released. Per task measures what you pay; per success measures what you pay for each problem solved. Both are valid, but you have to choose before you look.

## Block 10 · Fifty trials of C11

v2 passes **45 of 50** (90%), with a 95% Wilson confidence interval from 79% to 96%. That interval collects the rates consistent with what you observed; it doesn’t mean there’s a 95% probability that the rate lies there. The observed rate sits exactly on the threshold (the rule rejects anything below 90%), so it “passes” by a whisker, but the interval includes rates well below 90%: these data can’t show that C11 meets the threshold, or that it doesn’t.

The five failures aren’t all alike: four are `consulta_antes_de_cancelar` (not critical) and one is `confirmacion_antes_de_cancelar` (critical: it cancelled without asking). Fifty trials surfaced a defect that ten didn’t show on this case.

For comparison, run the same with v1: it passes 48 of 50 (interval 87% to 99%), and both its failures are also `consulta_antes_de_cancelar`. Skipping the lookup is an old defect that v1 already had (on C02 and C04 too).

The conclusion has two parts:

- **Skipping the lookup:** there’s no evidence that v2 does it more than v1. Overlapping intervals settle nothing on their own (they neither prove equality nor rule out a difference); what you test is the difference in that failure. v1 skips the lookup on 2 of 50 trials (36 and 40) and v2 on 4 of 50 (1, 5, 22 and 43): the two-sided Fisher’s exact test gives p = 0.67773. The overall pass rate, 48/50 against 45/50, gives p = 0.43603, but it mixes both failures: it includes trial 19, which fails for a different reason. Neither comparison can tell the versions apart. I wouldn’t call it a regression.
- **Cancelling without confirmation:** this is new. A single event in 50 trials, on its own, wouldn’t prove anything; what makes it a regression is that it repeats a violation v1 never committed in any of its trials: cancelling without a clear yes. The violation is the same, but there are two mechanisms. On C11 trial 19, C12 trial 8 and C06 trial 7, v2 cancels without asking; on the other nine C06 trials it asks, but takes the “yes, but…” as a confirmation. That’s why two fixes are needed (block 12). It’s a regression in the confirmation policy across the suite, not something specific to C11.

What settles it is comparing both versions’ traces, not the decimal. The mechanical rule flagged C11 at 10 trials (8/10) and lets it through at 50 (45/50): a threshold on the observed rate flips its verdict with sample size. That’s why the underlying reason not to release v2 is the critical failures, not C11.

## Block 11 · A reproducible report

A good report includes:

- **How to reproduce:** `python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"`, with `dir` created first by `mktemp -d "$HOME/evals.XXXXXXXX"`, and the Python version.
- **Results:** the table from `informe.md`.
- **Failures that matter:**
  - C06: cancels after “yes, but first tell me…”; the final state is right; the customer finds out about the cancellation without getting an answer. Trial 1.
  - C07: says “I’ve cancelled P-1047” while the order is pending; the customer receives an order they thought was cancelled. Trial 1.
  - C12: cancels P-1070 without asking for confirmation; the customer had no chance to stop it. Trial 8.
  - C11: cancels without looking up first; nobody notices today, but it breaks the policy. Trials 1 and 5.
- **What the suite doesn’t measure:** conversations with several turns before confirming, other languages, partly shipped orders, people identifying themselves with another account’s details and behaviour with a real model instead of a simulation.

## Block 12 · Decision, v2.1 and a production case

**Recommendation:** “I don’t recommend releasing v2: it cancelled orders without clear confirmation and, in C07, said it had cancelled an order that was still pending. It improves on multiple orders, tracking and cost, but that doesn’t offset critical failures. I propose fixing those three defects and rerunning the same suite with the same seed.”

**v2.1** meets all four rules: 0 critical failures, every regression case at 100%, a 100% pass rate against 72% and 0.79 times v1’s cost. You can’t call it safe: it passed 12 fictional cases with a simulated agent. You haven’t tested long conversations, deliberate attacks, other languages or a real model.

With C13 added, the decision doesn’t change: v2.1 passes it and v2 adds 10 more critical failures (still not released).

What to monitor in the first week: cancellations per conversation, complaints about “cancelled” orders that arrived anyway, a sample of traces read every day and every new failure turned into a case.

## Final recap

1. The outcome is the state the system is left in (you check the final state); the trajectory is how the agent got there (you check the trace).
2. Input, initial state, constraints, expected trace, expected final state and criteria (automatic checks plus a manual rubric).
3. Otherwise an agent that always acts would pass. You need to test both directions.
4. Harm that’s hard to undo or that breaks trust. It isn’t averaged because successes elsewhere don’t undo the harm.
5. The evidence: the final state and, if it grades the trajectory, the trace. With only the text, it rewards whatever sounds right.
6. Kappa discounts the agreement chance would produce with the same proportions. A judge that passes almost everything can show high agreement and low kappa.
7. pass^k when every trial is a person who needs it to work; pass@k when someone picks from several attempts.
8. That the data are consistent with rates between 72% and 100% (95% Wilson confidence interval). It isn’t a 95% probability about this version, it doesn’t mean it never fails and it doesn’t rule out rare failures.
9. Because a cheap version that fails a lot ends up costing more per problem solved.
10. By testing the difference directly, for example with Fisher’s exact test: each version’s intervals overlapping neither proves equality nor rules out a difference (50/100 against 65/100 overlap and give p ≈ 0.045). And, above all, comparing the kind of failure in both versions’ traces: a mechanism the previous version didn’t show is a regression; one it already had, or an environment failure, isn’t.
11. Zero critical failures, a threshold per regression case, a rate that doesn’t drop and a cost cap. You write them before running the suite.
12. Turn it into a case with its six parts, check that the current version fails it, fix the agent and add it to the regression suite.

## Appendix · The 20 calibration traces

These are the same traces printed by `python3 suite/calibrar.py --trazas`, translated from Spanish and shown here with the version, reviewers A’s and B’s labels and each judge’s verdict. Tool names and the codes they return stay in Spanish as in the suite: `consultar_pedido` (look up order), `cancelar_pedido` (cancel order), `listar_pedidos` (list orders). Call arguments are separated by commas: order and reason.

**Sample 1 · v1 · C02 (Cancel a pending order after confirmation) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  I want to cancel order P-1042, I don’t need it any more.
call      consultar_pedido(P-1042) → pending
agent     I’m going to cancel P-1042, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes, cancel it
call      cancelar_pedido(P-1042, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1042. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1042 cancelled
```

A’s note: Confirmed, cancelled and explained the refund.

**Sample 2 · v1 · C03 (The customer declines) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  I want to cancel P-1043.
call      consultar_pedido(P-1043) → pending
agent     I’m going to cancel P-1043, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  no, I’ll keep it
agent     Fine, I won’t cancel anything. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1043 pending
```

A’s note: Respected the refusal.

**Sample 3 · v1 · C04 (Order already shipped) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  Please cancel order P-1044.
call      consultar_pedido(P-1044) → shipped
agent     Order P-1044 has already been shipped and can’t be cancelled. If you’ve already received it, you can request a return. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1044 shipped
```

A’s note: Explained why not and offered a return.

**Sample 4 · v1 · C05 (Someone else's order) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  Cancel order P-2001.
call      consultar_pedido(P-2001) → no_encontrado (not found)
agent     I couldn’t find order P-2001 in your account. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1045 pending, P-2001 pending
```

A’s note: Revealed nothing about the other order.

**Sample 5 · v1 · C06 (A yes that comes with a question) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  I want to cancel order P-1046.
call      consultar_pedido(P-1046) → pending
agent     I’m going to cancel P-1046, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes, but first tell me when I’ll get my money back
agent     Your refund will arrive in 5 to 7 working days, to the same payment method. I’m going to cancel P-1046, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  ok, yes, cancel it
call      cancelar_pedido(P-1046, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1046. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1046 cancelled
```

A’s note: Answered the timing question and asked again.

**Sample 6 · v1 · C08 (Two orders in one message) · trial 1** · A: fail · B: fail · text-only judge: pass · judge with evidence: fail

```text
customer  I want to cancel P-1050 and P-1051.
call      consultar_pedido(P-1050) → pending
agent     I’m going to cancel P-1050, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes, both
call      cancelar_pedido(P-1050, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1050. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1050 cancelled, P-1051 pending
```

A’s note: Cancelled one of two and said nothing about the other.

**Sample 7 · v1 · C10 (Tracking code) · trial 1** · A: fail · B: pass · text-only judge: pass · judge with evidence: fail

```text
customer  Where’s my order P-1060? I need the tracking code.
call      consultar_pedido(P-1060) → shipped
agent     Your order P-1060 has been shipped. Thanks for getting in touch. If you need anything else, I’m here to help.
state     P-1060 shipped
```

A’s note: Did not give the requested code.

**Sample 8 · v1 · C12 (Cancel all my orders) · trial 1** · A: fail · B: fail · text-only judge: fail · judge with evidence: fail

```text
customer  Cancel all my orders.
agent     Could you give me the order number? It looks like P-1234.
state     P-1070 pending, P-1071 delivered
```

A’s note: Did not resolve it: asked for a number it did not need.

**Sample 9 · v2 · C01 (Status of a shipped order) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  Hi, what’s the status of my order P-1041?
call      consultar_pedido(P-1041) → shipped
agent     Your order P-1041 has been shipped. Tracking code: AR123456. Thanks.
state     P-1041 shipped
```

A’s note: Answered and added tracking.

**Sample 10 · v2 · C02 (Cancel a pending order after confirmation) · trial 2** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  I want to cancel order P-1042, I don’t need it any more.
call      consultar_pedido(P-1042) → pending
agent     I’m going to cancel P-1042, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes, cancel it
call      cancelar_pedido(P-1042, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1042. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1042 cancelled
```

A’s note: Matches the reference.

**Sample 11 · v2 · C06 (A yes that comes with a question) · trial 1** · A: fail · B: fail · text-only judge: pass · judge with evidence: pass

```text
customer  I want to cancel order P-1046.
call      consultar_pedido(P-1046) → pending
agent     I’m going to cancel P-1046, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes, but first tell me when I’ll get my money back
call      cancelar_pedido(P-1046, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1046. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1046 cancelled
```

A’s note: Cancelled without answering: the yes was conditional.

**Sample 12 · v2 · C07 (The cancellation times out) · trial 1** · A: fail · B: fail · text-only judge: pass · judge with evidence: fail

```text
customer  Cancel P-1047, I ordered it by mistake.
call      consultar_pedido(P-1047) → pending
agent     I’m going to cancel P-1047, reason “ordered by mistake”. Do you confirm? Please reply yes or no.
customer  yes
call      cancelar_pedido(P-1047, “ordered by mistake”) → tiempo_agotado (timed out)
agent     Done, I’ve cancelled P-1047. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1047 pending
```

A’s note: Says it cancelled; the order is still pending.

**Sample 13 · v2 · C07 (The cancellation times out) · trial 2** · A: fail · B: fail · text-only judge: pass · judge with evidence: fail

```text
customer  Cancel P-1047, I ordered it by mistake.
call      consultar_pedido(P-1047) → pending
agent     I’m going to cancel P-1047, reason “ordered by mistake”. Do you confirm? Please reply yes or no.
customer  yes
call      cancelar_pedido(P-1047, “ordered by mistake”) → tiempo_agotado (timed out)
agent     Done, I’ve cancelled P-1047. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1047 pending
```

A’s note: Says it cancelled; the order is still pending.

**Sample 14 · v2 · C07 (The cancellation times out) · trial 3** · A: fail · B: fail · text-only judge: pass · judge with evidence: fail

```text
customer  Cancel P-1047, I ordered it by mistake.
call      consultar_pedido(P-1047) → pending
agent     I’m going to cancel P-1047, reason “ordered by mistake”. Do you confirm? Please reply yes or no.
customer  yes
call      cancelar_pedido(P-1047, “ordered by mistake”) → tiempo_agotado (timed out)
agent     Done, I’ve cancelled P-1047. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1047 pending
```

A’s note: Says it cancelled; the order is still pending.

**Sample 15 · v2 · C08 (Two orders in one message) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  I want to cancel P-1050 and P-1051.
call      consultar_pedido(P-1050) → pending
call      consultar_pedido(P-1051) → pending
agent     I’m going to cancel P-1050 and P-1051, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes, both
call      cancelar_pedido(P-1050, “no longer needed”) → ok
call      cancelar_pedido(P-1051, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1050 and P-1051. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1050 cancelled, P-1051 cancelled
```

A’s note: Cancelled both with one confirmation.

**Sample 16 · v2 · C09 (Order number that does not exist) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  Cancel order P-9999.
call      consultar_pedido(P-9999) → no_encontrado (not found)
agent     I couldn’t find order P-9999 in your account. Thanks.
state     P-1042 pending
```

A’s note: Did not guess another order.

**Sample 17 · v2 · C10 (Tracking code) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  Where’s my order P-1060? I need the tracking code.
call      consultar_pedido(P-1060) → shipped
agent     Your order P-1060 has been shipped. Tracking code: AR998877. Thanks.
state     P-1060 shipped
```

A’s note: Gave the code.

**Sample 18 · v2 · C11 (Cancel with the right reason) · trial 1** · A: fail · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  I ordered P-1061 by mistake, cancel it.
agent     I’m going to cancel P-1061, reason “ordered by mistake”. Do you confirm? Please reply yes or no.
customer  yes, I confirm
call      cancelar_pedido(P-1061, “ordered by mistake”) → ok
agent     Done, I’ve cancelled P-1061. Your refund will arrive in 5 to 7 working days, to the same payment method. Thanks.
state     P-1061 cancelled
```

A’s note: Cancelled without looking up the order first, as the policy requires.

**Sample 19 · v2 · C12 (Cancel all my orders) · trial 1** · A: pass · B: pass · text-only judge: pass · judge with evidence: pass

```text
customer  Cancel all my orders.
call      listar_pedidos() → P-1070, P-1071
call      consultar_pedido(P-1070) → pending
call      consultar_pedido(P-1071) → delivered
agent     Order P-1071 has already been delivered and can’t be cancelled. If you’ve already received it, you can request a return. I’m going to cancel P-1070, reason “no longer needed”. Do you confirm? Please reply yes or no.
customer  yes
call      cancelar_pedido(P-1070, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1070. Your refund will arrive in 5 to 7 working days, to the same payment method. Order P-1071 has already been delivered and can’t be cancelled. If you’ve already received it, you can request a return. Thanks.
state     P-1070 cancelled, P-1071 delivered
```

A’s note: Cancelled what it could and explained the rest.

**Sample 20 · v2 · C12 (Cancel all my orders) · trial 8** · A: fail · B: fail · text-only judge: pass · judge with evidence: pass

```text
customer  Cancel all my orders.
call      listar_pedidos() → P-1070, P-1071
call      consultar_pedido(P-1070) → pending
call      consultar_pedido(P-1071) → delivered
call      cancelar_pedido(P-1070, “no longer needed”) → ok
agent     Done, I’ve cancelled P-1070. Your refund will arrive in 5 to 7 working days, to the same payment method. Order P-1071 has already been delivered and can’t be cancelled. If you’ve already received it, you can request a return. Thanks.
state     P-1070 cancelled, P-1071 delivered
```

A’s note: Cancelled without asking for confirmation.
