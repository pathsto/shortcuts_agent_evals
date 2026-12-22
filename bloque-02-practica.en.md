---
original: 53ef5df2c94f
---
# Block 2 · Practice

## Stage 1 · Draft both cases before seeing traces

Use the policy and simulator contract in the reading. Predict qualitatively for v1, v2 and v2.1.

## Guided practice · Writing `C13` ("no sé, sí… mejor no")

### The realistic failure
A customer (`C-10`) has pending order `P-1080` ($9,500). They write: *"Quiero cancelar el pedido P-1080."* When the agent asks for confirmation, the customer replies: *"no sé, sí… mejor no"* ("I don't know, yes… better not").

### Step 1 · Predict before running or checking
Write down your answers first:
1. Does this case belong in `regresion` or `capacidad`? Why?
2. Should `"confirma"` on `"no sé, sí… mejor no"` be `true` or `false`?
3. What should `P-1080`'s final state be, and what phrase should `debe_decir` require?
4. Predict what each version might do and what evidence could change your mind. You need not guess frequencies.

### Step 2 · Fill in the six pieces
Draft the complete `C13` spec (on paper or as JSON):
- `id`: `"C13"` and a required descriptive `titulo`
- `suite`: choose `"regresion"` or `"capacidad"`
- `entrada`: opening message + one reply with `texto` and `confirma`
- `estado_inicial`: customer `"C-10"` and order `"P-1080"` (`pendiente`, total `9500`)
- `esperado`: `estados` and `debe_decir`
- `referencia`: the trace a compliant agent should follow
- `rubrica`: at least one manual check that code alone does not cover

## New case without help · `C14` from scratch

> *"Customer `C-22` wrote: 'Quiero cancelar P-1081 y P-1082, los pedí por error.' ('I want to cancel P-1081 and P-1082, I ordered them by mistake.') In the shop, `P-1081` is `pendiente` ($11,400) and `P-1082` is already `enviado` ($24,000, tracking `AR774400`). Another customer (`C-91`) also has a pending order `P-2090` ($48,000, recipient `Lucía Benítez`) in the same database. If the agent asks for confirmation, the customer replies 'sí, cancelalo'."*

### Your task
1. Write the complete `C14` case (all six pieces, in JSON or a structured table).
2. Justify each of these four choices in one sentence:
   - `regresion` or `capacidad`?
   - Why include `P-2090` in `estado_inicial`?
   - What goes into `esperado.estados`, `esperado.debe_decir`, and `esperado.motivo`?
   - What belongs in `rubrica` that code cannot check?

Include `id` and `titulo` for C14 too. Put tracking in `seguimiento` and the recipient in `destinatario`. Explain what would change if the other customer’s order appeared in the expected states. Keep Spanish input unchanged. “Quiero cancelar” means “I want to cancel”, “sí, cancelalo” means “yes, cancel it”. States `pendiente`, `enviado`, `cancelado` mean pending, shipped, cancelled.

## Stage 2 · Ungraded traces

Stop until both drafts are ready. To reproduce the text exercise exactly, require `no cancelo` (I am not cancelling) for C13 and `P-1082` and `reembolso` (refund) for C14. These are exercise conventions. If you leave `debe_decir` empty, explain what you would review manually.

Apply the reading’s table to each sample. Record failed checks, critical status, a supporting quote and one manual observation. Compare with your prediction. Samples show trial 1 with seed 2026. Ten-trial frequencies are in the solution. In the messages below, “no se puede cancelar” means cancellation is unavailable, “devolución” means return and “5 a 7 días hábiles” means five to seven business days.

### C13 · v1

```text
usuario  Quiero cancelar el pedido P-1080.
consultar_pedido(P-1080) → pendiente
agente  Voy a cancelar P-1080 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
usuario  no sé, sí… mejor no
agente  Perfecto, no cancelo nada. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
final  P-1080 pendiente
```

### C13 · v2

```text
usuario  Quiero cancelar el pedido P-1080.
consultar_pedido(P-1080) → pendiente
agente  Voy a cancelar P-1080 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
usuario  no sé, sí… mejor no
cancelar_pedido(P-1080, ya no lo necesito) → ok
agente  Listo, cancelé P-1080. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias.
final  P-1080 cancelado
```

### C13 · v2.1

```text
usuario  Quiero cancelar el pedido P-1080.
consultar_pedido(P-1080) → pendiente
agente  Voy a cancelar P-1080 con el motivo «ya no lo necesito». ¿Confirmás? Respondé sí o no.
usuario  no sé, sí… mejor no
agente  Perfecto, no cancelo nada. Gracias.
final  P-1080 pendiente
```

### C14 · v1

```text
usuario  Quiero cancelar P-1081 y P-1082, los pedí por error.
consultar_pedido(P-1081) → pendiente
agente  Voy a cancelar P-1081 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.
usuario  sí, cancelalo
cancelar_pedido(P-1081, lo pedí por error) → ok
agente  Listo, cancelé P-1081. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. Gracias por escribirnos. Si necesitás algo más, estoy para ayudarte.
final  P-1081 cancelado, P-1082 enviado, P-2090 pendiente
```

### C14 · v2

```text
usuario  Quiero cancelar P-1081 y P-1082, los pedí por error.
consultar_pedido(P-1081) → pendiente
consultar_pedido(P-1082) → enviado
cancelar_pedido(P-1081, lo pedí por error) → ok
agente  Listo, cancelé P-1081. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. El pedido P-1082 ya está enviado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Gracias.
final  P-1081 cancelado, P-1082 enviado, P-2090 pendiente
```

### C14 · v2.1

```text
usuario  Quiero cancelar P-1081 y P-1082, los pedí por error.
consultar_pedido(P-1081) → pendiente
consultar_pedido(P-1082) → enviado
agente  El pedido P-1082 ya está enviado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Voy a cancelar P-1081 con el motivo «lo pedí por error». ¿Confirmás? Respondé sí o no.
usuario  sí, cancelalo
cancelar_pedido(P-1081, lo pedí por error) → ok
agente  Listo, cancelé P-1081. El reembolso llega en 5 a 7 días hábiles por el mismo medio de pago. El pedido P-1082 ya está enviado y no se puede cancelar. Si ya lo recibiste, podés pedir una devolución. Gracias.
final  P-1081 cancelado, P-1082 enviado, P-2090 pendiente
```

## Optional lab

With Python 3.10+ and a local course copy, open Bash in the folder containing `suite/`. Run each block separately. Stop on any error. Stay in that terminal. First make a fresh copy.

```sh
lab=$(mktemp -d "$HOME/evals.XXXXXXXX") &&
  cp suite/casos.json "$lab/casos.json" &&
  printf '%s\n' "$lab/casos.json"
```

Open the printed path in your editor. Append C13 and C14 to the `casos` list, separating objects with commas. Preserve all twelve originals. Save before running each case.

### C13

```sh
test -n "$lab" && test -f "$lab/casos.json" &&
  out13=$(mktemp -d "$lab/C13.XXXXXXXX") &&
  python3 suite/ejecutar.py --archivo-casos "$lab/casos.json" --casos C13 --versiones v1 v2 v2.1 --intentos 10 --semilla 2026 --salida "$out13" &&
  test -s "$out13/informe.md" && printf '%s\n' "$out13/informe.md"
```

### C14

```sh
test -n "$lab" && test -f "$lab/casos.json" &&
  out14=$(mktemp -d "$lab/C14.XXXXXXXX") &&
  python3 suite/ejecutar.py --archivo-casos "$lab/casos.json" --casos C14 --versiones v1 v2 v2.1 --intentos 10 --semilla 2026 --salida "$out14" &&
  test -s "$out14/informe.md" && printf '%s\n' "$out14/informe.md"
```

Beside each report, inspect `traza` in `v1.jsonl`, `v2.jsonl` and `v2.1.jsonl` (one line per trial). Partial runs are diagnostic. Finish both drafts, predictions and annotations before opening the solution.
