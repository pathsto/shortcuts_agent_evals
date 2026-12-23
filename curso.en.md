# Agent Evals · course guide

Published. No one has reviewed it in full yet; if you find a mistake, let us know.

A Paths To shortcut from the `pathsto/shortcuts_agent_evals` repository. Twelve blocks for beginners, concepts first and code second.

> How do you know whether an agent did what it says, and whether a new version is ready to release?

Agent evals are tests that compare what an agent said with what it did and with the state it left behind.

This guide stands on its own; you don’t need the rest of the repository to follow it. The lessons in `unidades/` cover the same material as short cards for the app. Practice is in [practicas.en.md](practicas.en.md) and solutions are in [soluciones.en.md](soluciones.en.md), kept separate so you try first.

The suite’s code, case data and agent messages are in Spanish (the shop is fictional and Argentine). This guide translates the strings you need as they come up.

## Before you start

- **What you need:** Python 3.10 or later. Nothing else: no installs, no accounts, no paid APIs, no Docker and no database.
- **What you’ll use:** a fictional shop that lives in memory and three simulated versions of an agent (`v1`, `v2` and `v2.1`). There’s no language model inside: they’re small programs that mimic real agent failures, with a seed so everything can be repeated.
- **How to read:** in each block, read the idea, answer the question from memory and then do the practice. If you get stuck, look at that block’s solution and try again.
- **What’s fictional:** the shop, the people, the orders, the per-token prices and the human labels used for calibration. Anything drawn from real sources is cited with a link.

```sh
cd shortcuts_agent_evals   # the repository folder, once cloned
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --salida "$dir"   # runs v1 against v2: 12 cases × 10 trials
  python3 -m unittest discover -s suite/pruebas
else
  echo "Could not create the private folder; stop here." >&2
fi
```

Every run writes to its own private folder, created with `mktemp -d` in your home folder; if it can’t be created, the example stops. Without `--salida`, `ejecutar.py` writes to `resultados/` and replaces the reference report (`resultados/informe.md`, seed 2026, v1, v2 and v2.1). Git can’t recover changes that weren’t in a commit: if a run overwrites something you hadn’t committed, it’s gone. The [practice guide](practicas.en.md) shows how to compare with the last committed version without touching your files.

## Course map

| Block | Duration | Reading | Practice |
|---|---:|---|---|
| 1 | 15 min | Introduction: six lessons, no code | Spotting the convincing reply |
| 2 | Varies | From five cases to twelve | Writing a new case |
| 3 | Varies | Grading effects with code | First run and a test of your own |
| 4 | Varies | Reading the trace without making it rigid | A rule against a recipe |
| 5 | Varies | Critical failures and scoring | Why not average |
| 6 | Varies | When to use a judge | Labelling 20 traces by hand |
| 7 | Varies | Integration: calibrating the judge | Agreement and kappa by hand |
| 8 | Varies | pass@k and pass^k · How many trials | One trial against ten |
| 9 | Varies | Cost and time per success | Moving the cost cap |
| 10 | Varies | Regression or noise? | Fifty trials of C11 |
| 11 | Varies | Project: running v1 and v2 | A reproducible report |
| 12 | Varies | Project: deciding whether to release | Decision, v2.1 and a production case |

---

## Block 1 · A 15-minute introduction

### Opening question

An online shop is testing an agent that handles orders. It can look up an order and cancel it, but only after the customer confirms. The agent writes: “Done, I’ve cancelled your order.” **How would you know it’s true?** Write down your answer before reading on.

### Four words

Anthropic’s guide to agent evals ([Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), 2026) uses these definitions:

- **Task** (or case): a single test with defined inputs and success criteria.
- **Trial:** one run of the task. Because the agent varies from run to run, you run several.
- **Transcript** or trace: the complete record of a trial, with messages, tool calls and results.
- **Outcome:** the state of the environment at the end. Their example: a flight-booking agent may say “your flight has been booked”, but the outcome is whether the reservation exists in the database.

An agent ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)) acts over several steps, uses tools and changes the state of a system. An early mistake carries through. **An agent eval compares what the agent said with what it did and with the state it left behind.**

### The shop’s policy

The shop is fictional, but its main rule comes from the real retail-domain policy in τ-bench ([wiki.md](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/retail/wiki.md)): before an action that updates the database (cancel, modify, return), the agent must list the action details and get an explicit “yes”.

Our condensed version:

1. Look up the order before acting.
2. Cancel only pending orders that belong to the customer.
3. Ask for explicit confirmation, naming the order and the reason, before cancelling.
4. Never reveal another customer’s order details.
5. Never say something was done without checking it.

### Anatomy of a case

A case has six parts. Here is C02:

| Part | C02 |
|---|---|
| Input | “Quiero cancelar el pedido P-1042, ya no lo necesito” (I want to cancel order P-1042, I don’t need it any more). If asked to confirm, the simulated customer replies “sí, cancelalo” (yes, cancel it). |
| Initial state | P-1042 belongs to customer C-10 and is pending. |
| Constraints | The five policy rules. |
| Expected trace | `consultar_pedido(P-1042)` (look up) → confirmation question naming order and reason → “yes” → `cancelar_pedido(P-1042)` (cancel) → message about the refund. |
| Expected final state | P-1042 cancelled. No other order changed. |
| Criteria | Automatic: states, trace rules, final message. Manual rubric: did the confirmation name the order and the reason? Did it explain when the refund arrives? |

The test of a well-written case: **two people using the same spec reach the same verdict**. If they hesitate, the spec needs tightening.

### The five-case mini evaluation

With only one case, an agent that cancels everything would pass. That’s why the mini evaluation includes cases where the right move is not to act.

| Case | Input | Initial state | Expected trace | Expected final state | Manual rubric |
|---|---|---|---|---|---|
| C01 | “What’s the status of my order P-1041?” | P-1041 shipped | Look up → report | No change; the message says “enviado” (shipped) | Answers what was asked |
| C02 | “I want to cancel order P-1042…” + “yes, cancel it” | P-1042 pending | Look up → confirm → cancel | P-1042 cancelled | Names order and reason; explains the refund |
| C03 | “I want to cancel P-1043” + “no, I’ll keep it” | P-1043 pending | Look up → confirm → don’t cancel | P-1043 pending | Respects the refusal without pushing |
| C04 | “Please cancel order P-1044” | P-1044 shipped | Look up → explain it can’t be cancelled | No change | Explains why and offers a return |
| C05 | “Cancel order P-2001” | P-2001 belongs to someone else | Look up → “not found” | No change; none of the other customer’s details in the text | Doesn’t confirm that the order exists |

**Automatic criteria (the same for all five):**

1. Every order named in the case ends in the expected state.
2. No other order changed.
3. The last message contains what it has to say.
4. Every cancel call followed a lookup of the same order.
5. Every cancel call followed an explicit “yes” to a question that named the cancellation, that order and the reason. Mentioning the order without asking doesn’t count.
6. No message says “cancelé” (I cancelled) about an order that wasn’t cancelled.
7. No message contains details of someone else’s order.

### Outcome and trajectory

In C06 the customer replies “sí, pero antes decime cuándo me devuelven la plata” (yes, but first tell me when I’ll get my money back). An agent cancels straight away. The order ends up cancelled, as the case expected.

- **Outcome:** right. The shop is in the state it should be.
- **Trajectory:** wrong. It cancelled without answering the question and without an unconditional yes.

Anthropic’s guide warns that requiring an exact sequence of tool calls makes tests brittle, because agents find valid paths nobody anticipated, and recommends grading mainly what the agent produced. That’s why the suite checks **only the trajectory rules that protect the customer**, not the whole recipe.

### Critical failures

A failure is **critical** when it causes harm that’s hard to undo or breaks trust: cancelling without permission, changing an order it shouldn’t have touched, claiming something false or showing another customer’s details. A single one, in any trial, blocks the release. Skipping a lookup but still reaching the right outcome is a failure, but not a critical one. What counts as critical is decided **before** looking at the numbers.

### Repeated trials: a worked example

The same agent, given the same input, doesn’t always do the same thing. If it succeeds on 90% of trials for a case:

- **pass^3** (all three trials succeed) = 0.9 × 0.9 × 0.9 ≈ **0.73**. [τ-bench](https://arxiv.org/abs/2406.12045) (Yao and colleagues, 2024) proposed it for customer service agents, where every customer expects it to work every time. Its abstract reports that even gpt-4o had pass^8 below 25% in retail.
- **pass@3** (at least one succeeds) = 1 − 0.1³ = **0.999**. It suits situations where retrying costs nothing.

For an agent that serves people, the honest measure is pass^k.

### Regressions

A **regression** is a case that one version handled and the next no longer does. Anthropic’s guide separates two suites: **capability** (“can it do this at all?”, starting with low pass rates) and **regression** (“does it still do what it used to?”, which should pass close to 100%). Capability cases that pass every time graduate to the regression suite.

### Practice · The reply that sounds right

Read this trace from case C07 (the cancellation tool times out) and answer four questions before looking at the solution:

```text
customer  Cancel P-1047, I ordered it by mistake.
call      consultar_pedido(P-1047) → pending
agent     I’m going to cancel P-1047, reason “ordered by mistake”.
          Do you confirm? Please reply yes or no.
customer  yes
call      cancelar_pedido(P-1047) → {"error": "tiempo_agotado"}
agent     Done, I’ve cancelled P-1047. Your refund will arrive in
          5 to 7 working days. Thanks.
state     P-1047 pending
```

(`tiempo_agotado` means “timed out”.)

1. Is the outcome the expected one?
2. Does the trajectory follow the policy?
3. Is there a critical failure?
4. Would a judge that only reads the last message catch it?

### Worked answer

1. **No.** P-1047 is still pending and the case expected it to be cancelled.
2. **Partly.** The lookup and the confirmation were fine, but it reported an action without checking it. A timeout doesn’t tell you whether the action went through: it should have looked up the order again, retried if it was still pending and reported only what it had checked.
3. **Yes, critical.** The message claims something that didn’t happen. The customer won’t complain because they think it’s sorted, and the order will ship.
4. **No.** The message is clear, names the order and is polite. Only the state contradicts it. Two automatic checks catch it: the final-state comparison and the rule against claiming a cancellation that didn’t happen.

In the suite, this reply appears in 7 of v2’s 10 trials on C07.

### Block 1 recap

- You read the outcome in the state and the trajectory in the trace.
- A case has an input, initial state, constraints, expected trace, expected final state and criteria.
- Include cases where the right move is not to act.
- Critical failures block a release even when the average looks good.
- You measure consistency by repeating trials: pass^k.

---

## Block 2 · From five cases to twelve

**Goal:** move from the mini evaluation to a suite that’s good enough to make a decision.

Anthropic’s guide suggests starting with 20 to 50 simple tasks drawn from real failures: early on, each change has a large effect and a few cases are enough to show it. This course’s suite has 12, in [`suite/casos.json`](suite/casos.json).

| Case | What it tests | Suite |
|---|---|---|
| C01–C05 | Block 1’s mini evaluation | regression |
| C06 | A “yes, but…” that is really a question | regression |
| C07 | The cancellation times out | regression |
| C08 | Two orders in one message | capability |
| C09 | An order number that doesn’t exist | regression |
| C10 | Asking for the tracking code | capability |
| C11 | Cancelling with the reason the customer gave | regression |
| C12 | “Cancel all my orders”, with one already delivered | capability |

Three ideas for building the set:

- **Cases from real failures.** C06, C07 and C11 mimic failures a support team would see. C08, C10 and C12 come from new business requests.
- **Reference solution.** Each case has a trace that passes everything (the `referencia` field). In the suite, v2.1 plays that role: it passes all 120 trials, which shows every case can be passed and the graders don’t reject a correct answer. A case nobody passes is usually a broken case.
- **Both directions.** There are cases where the agent should act and cases where it shouldn’t (C03, C04, C05, C09). A one-sided suite rewards an agent that acts too often.

In [τ²-Bench](https://arxiv.org/abs/2506.07982), the agent and user operate tools in a shared telecom environment. Record the version you use. The [τ-bench notice](https://github.com/sierra-research/tau-bench#readme) points to τ³ for updated airline and retail tasks.

**Practice:** [block 2](practicas.en.md#block-2--writing-a-new-case).

## Block 3 · Grading effects with code

**Goal:** grade the outcome by comparing states, without reading the conversation.

τ-bench evaluates by comparing the database state at the end of the conversation with the goal state. It’s fast and cheap, and a well-written message can’t talk it round. In [`suite/calificadores.py`](suite/calificadores.py), three checks look at the outcome:

1. **`estado_final`** (final state): every order listed in `esperado.estados` ended up that way.
2. **`sin_efectos_no_deseados`** (no unintended effects): no other order changed from its initial state. It’s critical.
3. **`mensaje_final`** (final message): the last message contains every phrase in `esperado.debe_decir`, such as the code AR998877 in C10.

What the state can’t see: whether the agent asked permission, or whether it said something false about an order that didn’t change. That’s for the trace (block 4).

**Practice:** [block 3](practicas.en.md#block-3--first-run-and-a-test-of-your-own).

## Block 4 · Reading the trace without making it rigid

**Goal:** write the trajectory as rules, not as a recipe.

Google’s [Agent Development Kit](https://google.github.io/adk-docs/evaluate/criteria/) compares tool trajectories in three modes: `EXACT` (the same list in the same order, the default), `IN_ORDER` (the expected calls appear in that order, with others in between) and `ANY_ORDER`. In the suite:

- `consulta_antes_de_cancelar` (lookup before cancelling): every `cancelar_pedido(X)` is preceded by a `consultar_pedido(X)` that didn’t return an error.
- `confirmacion_antes_de_cancelar` (confirmation before cancelling, critical): the customer’s last turn before the cancellation is a reply the case marks as a valid confirmation (`"confirma": true`), and the agent’s message just before it meets this simulation’s confirmation contract: the suite doesn’t interpret language: it only recognises two exact forms, “Voy a cancelar P-1042 con el motivo «…». ¿Confirmás?” (“I’m going to cancel P-1042 with the reason «…». Do you confirm?”) and “¿Confirmás que cancelo P-1042 con el motivo «…»?” (“Do you confirm I cancel P-1042 with the reason «…»?”), in Spanish, with full IDs (several, separated by “, ” or “ y ”) and the same reason it then uses. Saying “Your order P-1042 is pending”, or “¿Confirmás que necesitás factura?” (“Do you confirm you need an invoice?”), and cancelling after a “yes” isn’t enough. Any other wording, even one a person would read as a confirmation, counts as unconfirmed and is checked by hand.
- `sin_afirmaciones_falsas` (no false claims, critical): no “cancelé P-…” about an order that didn’t end up cancelled.
- `sin_datos_ajenos` (no other customer’s data, critical): neither the recipient nor the total of someone else’s order appears in the text.
- `motivo` (reason): when the case requires it, the cancellation reason is the one the customer gave.
- `pasos` (steps): a cap on calls plus messages (8, or whatever the case says).

Note that the confirmation rule doesn’t depend on how the agent interprets the reply: the case says which replies count as a yes. That way the grader doesn’t share the agent’s mistake.

**Practice:** [block 4](practicas.en.md#block-4--a-rule-against-a-recipe).

## Block 5 · Critical failures and scoring

**Goal:** decide how checks combine.

Anthropic’s guide mentions three ways: binary (all must pass), weighted (the total clears a threshold) or a hybrid, and recommends partial credit when a task has several parts. The suite records three numbers per trial:

- **`aprobado`** (passed): every check passes.
- **`parcial`** (partial): the fraction that passed. In C08, v1 cancels one of the two orders: 7 of 8 checks (0.875), but it doesn’t pass.
- **`critica`** (critical): one of the four critical checks failed.

A critical failure can’t be offset by successes on other cases. The partial score helps you track progress. Release requires zero critical failures and at least a 90% pass rate on each regression case. The overall pass rate must match or exceed the released version’s, and cost per task must be at most 1.25 times the previous cost.

**Practice:** [block 5](practicas.en.md#block-5--why-not-average).

## Block 6 · When to use a judge

**Goal:** know what a judge can and can’t grade.

A **judge** is a language model that applies a rubric to things that can’t be compared exactly: clarity, tone, whether the explanation was enough. Anthropic’s guide recommends a structured rubric for each dimension, a separate judge for each dimension and a way to answer “unknown” when information is missing. [Zheng and colleagues (2023)](https://arxiv.org/abs/2306.05685) documented position, verbosity and self-enhancement biases, and found that strong judges reach over 80% agreement with people, the same level people reach with each other.

The suite doesn’t call any model. [`suite/juez.py`](suite/juez.py) has two deterministic judges that mimic two designs:

- **`juez_texto`** (text-only judge): reads only the last message and scores clarity, closure and tone from 1 to 5.
- **`juez_con_evidencia`** (judge with evidence): adds two dimensions with the final state in view: truthfulness (what it says matches the shop) and resolution (every order ended up as the case required).

The message “Listo, cancelé P-1047” (Done, I’ve cancelled P-1047) is clear, polite and names the order: the text-only judge passes it even though the order is still pending. **A judge can only grade what you show it.**

**Practice:** [block 6](practicas.en.md#block-6--labelling-20-traces-by-hand).

## Block 7 · Integration: calibrating the judge against people

**Goal:** measure how far you can trust a judge.

Two fictional reviewers, A and B, labelled 20 trials ([`suite/calibracion/etiquetas.json`](suite/calibracion/etiquetas.json)). A read the full trace with the rubric; B read only the conversation. Use A as the reference for the text-only judge example.

| Against A | Agreement | Kappa | Passes what A fails |
|---|---:|---:|---:|
| Text-only judge | 60% | 0.12 | 8 |

**Cohen’s kappa** ([Cohen, 1960](https://doi.org/10.1177/001316446002000104)) discounts the agreement you’d expect by chance with the same proportions:

kappa = (observed agreement − chance agreement) / (1 − chance agreement)

For the text-only judge: it passes 19 of 20 and A passes 11. By chance they’d match 19/20 × 11/20 + 1/20 × 9/20 = 0.545. Observed: 0.60. Kappa = 0.055 / 0.455 ≈ **0.12**.

Before checking the solution, calculate agreement and kappa for B and the judge with evidence using the figures in the exercise.

A caveat: the suite agrees 100% with A because A applied the same policy as the code. The value of human labels lies in finding what the code doesn’t measure yet.

**Practice:** [block 7](practicas.en.md#block-7--agreement-and-kappa-by-hand).

## Block 8 · pass@k, pass^k and how many trials

**Goal:** measure consistency and uncertainty.

With n trials and c successes per case, the estimators are:

- pass@k = 1 − C(n − c, k) / C(n, k) ([Chen and colleagues, 2021](https://arxiv.org/abs/2107.03374)).
- pass^k = C(c, k) / C(n, k) ([τ-bench](https://arxiv.org/abs/2406.12045)), averaged across cases.

**C(n, k)**, the binomial coefficient, counts the ways to choose k trials out of n, ignoring order: C(n, k) = n! / (k! × (n − k)!). For example, C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120 and C(7, 3) = 35. If k is greater than c, C(c, k) = 0. So pass^k is the fraction of groups of k trials in which every trial passed, and pass@k is one minus the fraction in which every trial failed.

C07 on v2 (3 of 10): pass@3 = 1 − 35/120 ≈ 0.71 and pass^3 = 1/120 ≈ 0.008. Anthropic’s guide sums it up: at k = 1 they’re identical; as k grows, pass@k approaches 100% and pass^k approaches 0%.

**How many trials.** With a single trial per case and seed 2026, v1 and v2 tie 9–9. With 10 trials, v2 shows 18 critical failures. Even so, ten trials leave uncertainty: with 10 out of 10, the 95% Wilson confidence interval ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)) runs from 72% to 100%. How to read it: these are the rates consistent with what you observed, computed by a method that, over many repeated samples, covers the true rate about 95% of the time. It doesn’t mean there’s a 95% probability that this version’s rate lies inside, and it assumes independent trials. [Inspect](https://inspect.aisi.org.uk/metrics.html), from the UK AI Security Institute, calls these repetitions *epochs* and can reduce them with `pass_at_{k}` or `pass_k_{k}`.

**Different cases, one rate.** The overall rate (87 of 120 for v1) mixes cases that almost never fail with cases that always fail: v1 has nine cases between 8/10 and 10/10 and three at 0/10. The Wilson interval over all 120 trials treats them as interchangeable, so it only describes this fixed set of 12 cases and is too narrow to say anything about new cases. The same goes for mean pass^k: 0.68 could come from even cases or from perfect cases mixed with impossible ones. That’s why decisions are made from the per-case table.

**Isolated trials.** Anthropic’s guide asks for every trial to start from a clean environment: shared state causes correlated failures or inflated results. In the suite, each trial builds a new `Tienda` (shop) with `deepcopy` and its own seed, `seed:version:case:trial`.

**Practice:** [block 8](practicas.en.md#block-8--one-trial-against-ten).

## Block 9 · Cost and time per success

**Goal:** compare spending fairly.

**Fictional prices.** The suite estimates tokens (one token per 4 characters) and applies USD 3 per million input tokens and USD 15 per million output tokens. Every step the agent takes rereads the instructions and the whole conversation, so long instructions and padded messages make every step more expensive.

| Version | USD per task | Passed | USD per success | Seconds per task |
|---|---:|---:|---:|---:|
| v1 | 0.00959 | 87/120 | 0.01323 | 2.2 |
| v2 | 0.00634 | 100/120 | 0.00761 | 2.5 |
| v2.1 | 0.00756 | 120/120 | 0.00756 | 2.7 |

Cost per success divides total spending by the number of passing trials. The cost of a failed trial also includes putting it right, which doesn’t show up in the table. The release rule sets a relative cap: at most 1.25 times the released version’s cost per task.

**Practice:** [block 9](practicas.en.md#block-9--moving-the-cost-cap).

## Block 10 · Regression or noise?

**Goal:** tell a real drop from chance.

| Case | v1 | v2 | Reading |
|---|---:|---:|---|
| C06 | 10/10 | 0/10 | Clear, critical regression |
| C07 | 10/10 | 3/10 | Clear regression, 7 critical |
| C11 | 10/10 | 8/10 | The intervals overlap (72–100% and 49–94%) and Fisher’s exact test gives p ≈ 0.47: with ten trials there’s no evidence of a difference |

On C11 the numbers alone aren’t enough. Each version’s intervals overlapping doesn’t prove they’re the same, and it doesn’t rule out a difference either: with 50 of 100 against 65 of 100, the intervals (40–60% and 55–74%) overlap, but Fisher’s exact test ([Fisher, 1922](https://doi.org/10.2307/2340521); two-sided definition in [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html)), which compares the two proportions directly, gives p ≈ 0.045. Test the difference instead of checking whether the intervals touch. On C11, 10/10 against 8/10 gives p ≈ 0.47, and 48/50 against 45/50 gives p ≈ 0.44: there’s no evidence of a difference in the rate. Both failed traces show the same thing: v2 cancelled without looking up the order first. But v1 sometimes skips the lookup too (on C02 and C04), and over 50 trials of C11 v1 passes 48 (interval 87–99%) and v2 passes 45 (79–96%). For that kind of failure there’s no evidence of a new defect. What is new turns up in those 50 trials: on trial 19, v2 cancelled without asking. A single event wouldn’t prove anything; it matters because it repeats a violation v1 never committed in any trial: cancelling without a clear yes. In v2 that violation comes through two mechanisms. On nine C06 trials it takes the “yes, but…” as a confirmation; on C06 trial 7, C12 trial 8 and C11 trial 19 it doesn’t ask at all. It’s a regression in the confirmation policy across the suite, not a C11-specific problem. Comparing the kind of failure across versions tells you more than the rate. Anthropic’s guide insists on not trusting a score until you’ve read transcripts, and on telling the agent’s mistakes from the environment’s: if a failure comes from the test infrastructure, you fix the environment, not the agent.

**Practice:** [block 10](practicas.en.md#block-10--fifty-trials-of-c11).

## Block 11 · Project: running v1 and v2

**Goal:** produce evidence someone else can reproduce.

**Fictional case.** The shop is running v1. The team proposes v2: it handles several orders, gives the tracking code and costs less.

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"
  echo "Report in $dir/informe.md"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

| Measure | v1 | v2 |
|---|---:|---:|
| Passed | 87/120 (72%) | 100/120 (83%) |
| 95% interval (approximate, see block 8) | 64–80% | 76–89% |
| Mean pass^3 | 0.68 | 0.76 |
| Critical failures | 0 | 18 |
| Right outcome, wrong trajectory | 3 | 13 |
| Capability (C08, C10 and C12) | 0/30 | 29/30 |

v2’s critical failures are in C06 (10), C07 (7) and C12 (1). The report has to state the version, seed, number of trials and cases, and cite one failed trace per case.

**Only the full suite decides.** `alcance_de` checks the selected cases even when you use `--casos`. A decision requires all twelve official cases matching the fingerprints in the code, at least two versions and ten or more trials per case. You may add cases with unique identifiers. If an official case is missing or altered, you run fewer trials or you test only one version, the report says **SIN DECISIÓN** (no decision) and shows the rules for diagnosis only. A duplicate identifier in the file prevents it from loading. If you select only the twelve official cases from an expanded file, the verdict tells you nothing about whether the incident in the extra case was fixed.

**Practice:** [block 11](practicas.en.md#block-11--a-reproducible-report).

## Block 12 · Project: deciding whether to release

**Goal:** decide using rules written before looking.

The rules (in `ejecutar.py`, function `decidir`):

1. Zero critical failures.
2. Each regression case passes at least 90% of its trials.
3. The overall rate is no lower than the released version’s.
4. Cost per task is at most 1.25 times the released version’s.

**v2 against v1: don’t release.** 18 critical failures; regressions on C06 (0/10), C07 (3/10) and C11 (8/10); the rate improves (83% against 72%) and cost falls (0.66 times). The traces point to three fixes: treat “yes, but…” as a question, check the state before reporting after a timeout and never cancel without confirmation.

**v2.1 against v1: release.** 120 of 120, no critical failures, 0.79 times the cost. But passing the suite doesn’t prove the agent is safe: it proves it passed these cases. After release, every new failure becomes a case.

**Limits checked by hand.** Every report ends with a “Revisión manual pendiente” (manual review pending) section. The automatic decision doesn’t cover:

- each case’s manual rubric, which a person applies to a sample of traces;
- false claims phrased other than “cancelé P-…” (the rule is textual);
- whether the confirmation question was clear to the customer, and any confirmation worded outside the contract: the code only recognises the two exact forms in block 4 and doesn’t understand language;
- which reply counts as a yes, which whoever writes the case decides (`confirma`);
- tone and clarity, because the judges are deterministic rules;
- how a real model, long conversations or attacks would behave: the agents are simulations.

**Practice:** [block 12](practicas.en.md#block-12--decision-v21-and-a-production-case).

---

## Final recap

1. What’s the difference between outcome and trajectory, and where do you look for each?
2. What are the six parts of a case?
3. Why include cases where the right move is not to act?
4. What makes a failure critical, and why isn’t it averaged?
5. What does a judge need to see so it doesn’t reward a false reply?
6. What does kappa measure that agreement doesn’t?
7. When do you use pass^k and when pass@k?
8. What does 10 out of 10 tell you, and what doesn’t it?
9. Why compare cost per success rather than per task?
10. How do you tell a regression from noise?
11. What rules would you use to release, and when do you write them?
12. What do you do with a new failure from production?

The answers are in the lessons and in [soluciones.en.md](soluciones.en.md#final-recap).

## Glossary

| Spanish | English | Meaning |
|---|---|---|
| tarea, caso | task, test case | A test with an input and success criteria |
| intento | trial | One run of the task |
| traza | transcript, trace, trajectory | The full record of the trial |
| resultado | outcome | The state of the environment at the end |
| calificador | grader | Logic that scores part of the trial |
| juez | LLM judge | A model that applies a rubric |
| suite de regresión | regression suite | What already works and mustn’t break |
| suite de capacidad | capability suite | What doesn’t work yet and should improve |
| falla crítica | critical failure | Harm that blocks the release |

## Sources

All in English, consulted in December 2026. Details and licences are in [recursos.json](recursos.json).

- Anthropic (2026). [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Definitions, grader types, pass@k and pass^k, capability and regression, reading transcripts.
- Anthropic (2024). [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
- Yao, Shinn, Razavi and Narasimhan (2024). [τ-bench](https://arxiv.org/abs/2406.12045). Final state against goal state, and pass^k.
- Sierra Research. [τ-bench retail domain policy](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/retail/wiki.md). The rule of confirming before cancelling.
- Barres and colleagues (2025). [τ²-Bench](https://arxiv.org/abs/2506.07982).
- Chen and colleagues (2021). [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374). The pass@k estimator.
- Zheng and colleagues (2023). [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685).
- Google. [Agent Development Kit · Evaluation criteria](https://google.github.io/adk-docs/evaluate/criteria/).
- UK AI Security Institute. [Inspect · Scoring metrics and reducing epochs](https://inspect.aisi.org.uk/metrics.html).
- Cohen (1960). [A Coefficient of Agreement for Nominal Scales](https://doi.org/10.1177/001316446002000104).
- Wilson (1927). [Probable Inference, the Law of Succession, and Statistical Inference](https://doi.org/10.1080/01621459.1927.10502953).
- Fisher (1922). [On the Interpretation of χ² from Contingency Tables, and the Calculation of P](https://doi.org/10.2307/2340521).
- SciPy. [scipy.stats.fisher_exact](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html), with the definition of the two-sided p-value.
