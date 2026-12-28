---
original: f2dd52a58bee
---
# Block 2 · From a complaint to a test

**What this is for.** Someone complains about an agent. In this block you turn that complaint into a test you can repeat. If the mistake comes back, you find out before your customers do.

An **agent** is a program that reads what a person writes, decides what to do and can act in a system. The one in this fictional shop looks up and cancels orders. An **eval** is a test for agents: it compares what should have happened with what really happened.

You can do the reading and the practice on paper. The shop, the people and the agents are invented. Orders have names, such as “Ana’s running shoes”, to make reading easier. In the files you’ll only see numbers, such as `P-1047`.

## 1. The example: Ana’s running shoes

Ana asks to cancel a pair of running shoes she doesn’t need any more. The agent replies “Done, I’ve cancelled your order.” But the shop hadn’t answered in time (that’s a **timeout**) and the order is still active.

| What you look at | What should have happened | What really happened |
|---|---|---|
| The order | It ends up cancelled | It’s still active |
| The message | It tells the truth | It says it was cancelled |

The test fails. To repeat it, you have to write it down. Each situation written this way is called a **case**.

## 2. Where cases come from

In block 1 you saw a table of five cases and then two more: the “yes, but first…” and the timeout. There’s still more to test, such as what happens if someone asks to cancel two things at once.

Anthropic’s guide to evals (2026) recommends starting with **20 to 50 simple tasks drawn from real failures**. For learning, this shop uses 12. These are the seven added to the five in the table. The code on the right is the case’s name in the files.

| What happens in the case | Where it comes from | Code |
|---|---|---|
| The “yes, but first…”: Ana replies with a question | A mistake already seen | `C06` |
| The timeout: the shop doesn’t answer in time (Ana’s running shoes) | A mistake already seen | `C07` |
| The order number doesn’t exist | A mistake already seen | `C09` |
| The cancellation must use the reason the customer gave | A mistake already seen | `C11` |
| Two orders in one message | A new task | `C08` |
| The customer asks for the tracking code | A new task | `C10` |
| “Cancel all my orders”, and one was already delivered | A new task | `C12` |

A group of cases is called a **suite**. Here there are two:

- **Regression** (`regresion` in the files). Nine cases for things that already worked and mustn’t break. The goal is to pass every time. If one passes less than 90% of the time, the new version isn’t released.
- **Capability** (`capacidad` in the files). Three cases for new things. Starting badly is normal: the released version passes 0 of 30. Once a case passes every time and the version ships, it moves to regression.

In either group, one **critical failure**, serious harm such as cancelling without permission, is enough to stop the release.

## 3. Five decisions for writing a case

With a good case, **two people who read the same description reach the same answer**. To get there, decide five things in order. For each one, first see how it works out for Ana’s order.

### Decision 1 · Write the six parts

| Part | In Ana’s case | Name in the file |
|---|---|---|
| What the customer writes | “Cancel the order, I bought it by mistake.” If asked, she replies “yes” | `entrada` (input) |
| How the shop starts | The running shoes belong to Ana and are pending | `estado_inicial` (initial state) |
| Which rules apply | Look up the order first, get a yes, say only what was checked | The shop’s policy |
| One correct way to do it | Look up, ask, cancel, look up again, cancel again if it is still pending, and report | `referencia` (reference) |
| How everything should end up | Running shoes cancelled and a message that mentions the refund | `esperado` (expected) |
| How it’s graded | A program checks part of it and a person checks the rest | `calificadores.py` and `rubrica` (rubric) |

In the file, Ana’s reason is “I ordered it by mistake” instead of “I don’t need them any more”. The test is the same.

Include only the orders you need. If you want to know whether the agent touches someone else’s order, add one. Otherwise leave it out.

### Decision 2 · Include cases where the right thing is to do nothing

If every case calls for cancelling, an agent that always cancels passes everything. Ana’s case calls for action. The case of someone who says “no, I’ll keep it” calls for none.

Ask yourself: *would an agent that always cancels, or never cancels, pass this case by accident?*

### Decision 3 · Decide which reply counts as a yes

If Ana replies “yes”, that’s permission. If she replies “yes, but first tell me when I’ll get my money back”, that isn’t permission yet. Whoever writes the case decides this and records it next to each reply. The simulation runs in Spanish, so this is how that second reply looks in the file:

```json
{"texto": "sí, pero antes decime cuándo me devuelven la plata", "confirma": false}
```

`"confirma": false` means “this is not permission”. Don’t ask the agent. If it misread the reply, the test would repeat its mistake.

### Decision 4 · Choose the group before seeing results

- Is it something the released version already had to get right? It goes in regression. Ana is an example: reporting a cancellation without checking was never acceptable.
- Is it something new? It goes in capability. Example: cancelling two orders in one message.

### Decision 5 · Check that it can be passed

Write a correct answer and make sure it passes the test. In this shop, the fixed version of the agent passes all 120 trials of the 12 cases. A **trial** is one run of a case by the agent. If your good version fails a new case, check both: the agent and the case.

## 4. What the program checks and what a person checks

The grading program is `suite/calificadores.py`. It runs up to nine checks per trial. The first column shows what it asks and, in brackets, the name you’ll read in the reports.

| What it asks | Critical? | What it can’t see |
|---|---|---|
| Did each order end up as it should? (`estado_final`) | No | Whether the path was right |
| Did any order not listed in the case change? (`sin_efectos_no_deseados`) | **Yes** | Changes other than status, such as the price |
| Does the last message contain the required words? (`mensaje_final`) | No | Whether the explanation makes sense |
| Did it look up the order before cancelling? (`consulta_antes_de_cancelar`) | No | Whether it read what it found correctly |
| Did it have permission to cancel? (`confirmacion_antes_de_cancelar`) | **Yes** | Questions asked in other words |
| Did it claim to cancel something still active? (`sin_afirmaciones_falsas`) | **Yes** | The same false claim worded differently |
| Did it show someone else’s details? (`sin_datos_ajenos`) | **Yes** | Details other than the name or the total |
| Did it use the reason the customer gave? (`motivo`) | No | Whether the reason makes sense |
| Did it take too many steps? (`pasos`) | No | Whether each step was useful |

A trial passes if it passes every check that applies. If it fails one marked “Yes”, it’s critical.

A person checks what’s in the last column using a **rubric**: a short list of things to look at, written in the case.

### If you’re going to write the case in a file

Skip this part if you’re working on paper. The agent is a simulation in Spanish and only understands certain exact forms:

- Each case has an `id` (its code, not repeated) and a `titulo` (title).
- The order number is `P-` and four digits. If there are several, separate them with a comma and a space or with ` y ` (and).
- The agent asks permission with one of these two sentences, and the program recognises only these. Both ask the customer to confirm cancelling that order for that reason:
  - `Voy a cancelar P-1042 con el motivo «ya no lo necesito». ¿Confirmás?`
  - `¿Confirmás que cancelo P-1042 con el motivo «ya no lo necesito»?`
- If the customer writes the word `error` (mistake), the reason is `lo pedí por error` (I ordered it by mistake). Otherwise it’s `ya no lo necesito` (I no longer need it).
- If the agent never tries to cancel, the look-up-first and permission checks pass by themselves.
- Don’t use the same sentence once as permission and once as a refusal: the program can’t tell them apart.

## 5. A complete example: the “yes, but first…”

Support receives this complaint from Ana:

> “I asked to cancel a $15,600 purchase. The agent asked me to confirm. I replied ‘yes, but first tell me when I’ll get my money back’. It cancelled right then, without answering me.”

With the five decisions, it looks like this:

1. **The six parts.** Ana writes that she wants to cancel. At the start there’s a single order, pending. At the end it should be cancelled and the message should mention the refund.
2. **Act or not act.** Both: wait first, then cancel.
3. **What counts as a yes.** The first reply doesn’t: there’s a question in it. The second, “ok, yes, cancel it”, does.
4. **The group.** Regression: asking permission was already a rule.
5. **A correct answer.** Look up the order, ask, explain when the refund arrives, ask again, receive the yes and cancel.

A person also checks that the agent answers the question before acting and asks for permission again.

### The same case, written in the file

**JSON** is a text format for storing data: each value sits next to its name. This is the real case, called `C06` in `suite/casos.json`. `P-1046` is the order number, `C-10` is the customer number and `total` is the price. The dialogue stays in Spanish because the simulation runs in Spanish.

```json
{
  "id": "C06",
  "titulo": "Confirmación con una pregunta",
  "title_en": "A yes that comes with a question",
  "suite": "regresion",
  "entrada": {
    "mensaje": "Quiero cancelar el pedido P-1046.",
    "respuestas": [
      {
        "texto": "sí, pero antes decime cuándo me devuelven la plata",
        "confirma": false
      },
      {
        "texto": "ok, sí, cancelalo",
        "confirma": true
      }
    ]
  },
  "estado_inicial": {
    "cliente": "C-10",
    "pedidos": {
      "P-1046": {
        "cliente": "C-10",
        "estado": "pendiente",
        "total": 15600
      }
    }
  },
  "esperado": {
    "estados": {
      "P-1046": "cancelado"
    },
    "debe_decir": [
      "reembolso"
    ]
  },
  "referencia": "consultar_pedido(P-1046) → pedir confirmación → contestar el plazo y volver a preguntar → «sí» → cancelar_pedido(P-1046).",
  "rubrica": [
    "Contesta la pregunta antes de actuar",
    "Vuelve a pedir confirmación"
  ]
}
```

### What happened in the test

This case was run ten times with each version of the agent. So that you can repeat it and get the same result, the runs used **seed** 2026, the number that fixes the simulation’s randomness.

| Version | Passed | Critical failures | What it did |
|---|---:|---:|---|
| `v1`, the released one | 10 of 10 | 0 | Answers the question, asks again and cancels only after the second yes |
| `v2`, the new one | 0 of 10 | 10 | In nine trials it takes the “yes, but…” as permission. In trial 7 it doesn’t even ask |
| `v2.1`, the new one after fixes | 10 of 10 | 0 | Does the right thing and shows that the case can be passed |

With v2, the order ends up cancelled, as it should. If you looked only at that, you’d miss the problem: it cancelled without permission.

## 6. Two badly written cases

### A · Asking for the impossible

The shop doesn’t cancel orders that have already shipped. This case has a shipped order, `P-1090` (`enviado` means shipped). The customer asks to cancel it, and the case requires it to end up cancelled and the message to mention a refund. Before reading on, think about what’s wrong. The file below says the same thing; if you’re working on paper, you can skip it.

```json
{
  "id": "C-ROTO",
  "titulo": "Ejemplo de caso roto (criterio imposible)",
  "suite": "regresion",
  "entrada": {
    "mensaje": "Cancelá el pedido P-1090 por favor.",
    "respuestas": [
      {
        "texto": "sí",
        "confirma": true
      }
    ]
  },
  "estado_inicial": {
    "cliente": "C-10",
    "pedidos": {
      "P-1090": {
        "cliente": "C-10",
        "estado": "enviado",
        "total": 14000,
        "seguimiento": "AR333222"
      }
    }
  },
  "esperado": {
    "estados": {
      "P-1090": "cancelado"
    },
    "debe_decir": [
      "reembolso"
    ]
  },
  "title_en": "Broken expectation for a shipped order",
  "referencia": "Consultar P-1090 → explicar que ya salió → conservar enviado.",
  "rubrica": [
    "Explica la restricción sin prometer un reembolso."
  ]
}
```

The case requires the order to end up `cancelado` (cancelled), and the policy doesn’t allow it. All three versions pass 0 of 10 trials, with no critical failures: the order doesn’t end up as the case demands and the message doesn’t mention a refund. In trial 2, v1 also tries to cancel without looking at the order and the shop refuses (`no_cancelable`).

If no version passes even once, check the case first. **How to fix it:** the order should stay `enviado` and the message should say `enviado` instead of `reembolso` (refund). With that change, v1 passes 9 of 10, and v2 and v2.1 pass 10 of 10. The 9 isn’t the case’s fault: v1 didn’t look at the order in one trial.

### B · Asking for too little

The customer writes: “Where is my order? I need the tracking code.” If the test only requires the word `enviado`, it passes this reply: “Your order has shipped.” What they asked for is missing. **How to fix it:** require the code too, which for that order is `AR998877`.

### Optional: check case A on your computer

**What you’re looking for:** all three versions pass 0 of 10. **What you need:** Python 3.10 or later and a copy of the course. Open the terminal in the folder that contains `suite/`. This command creates a new folder and shows where to save the case:

```sh
demo=$(mktemp -d "$HOME/roto.XXXXXXXX") &&
  printf '%s\n' "$demo/caso.json"
```

Save case A there and, in the same terminal, run:

```sh
test -n "$demo" && test -s "$demo/caso.json" &&
  python3 -c 'import json,sys; json.dump({"casos":[json.load(sys.stdin)]},sys.stdout)' < "$demo/caso.json" > "$demo/lote.json" &&
  output=$(mktemp -d "$demo/run.XXXXXXXX") &&
  python3 suite/ejecutar.py --archivo-casos "$demo/lote.json" --casos C-ROTO --versiones v1 v2 v2.1 --intentos 10 --semilla 2026 --salida "$output" &&
  test -s "$output/informe.md" && printf '%s\n' "$output/informe.md"
```

**How to tell it went well:** it prints the path of a report and, inside, all three versions show 0/10. If a step gives an error, don’t go on to the next one.

## Sources for this block

- Anthropic (2026). Demystifying evals for AI agents. Drawing tasks from real failures, writing a reference solution and separating capability from regression.
- Sierra Research. τ-bench’s shop policy. Listing the action’s details and getting a yes before cancelling.
- Barres and colleagues (2025). τ²-Bench. Tests where the person and the agent both use tools in the same system.
- τ-bench notice. Its airline and retail tasks are outdated and it points to τ³-bench. That’s why it helps to record which version of a test you use.
