# Agent Evals · course guide

Published. No one has reviewed it yet; if you find a mistake, let us know.

A Paths To shortcut from the `pathsto/shortcuts_agent_evals` repository. Twelve blocks for beginners, concepts first and code second.

Ana asks a shop’s agent to cancel her order. The agent replies “Done, I’ve cancelled your order.” Three days later, the parcel arrives anyway.

How do you find out about a mistake like that before Ana does? With an **eval**: a test that gives the agent a situation and compares what should have happened with what really happened. An **agent** is a program that uses artificial intelligence to read what people write, reply and do things, such as cancelling an order.

Ana and the shop are made up. Block 1 tells this story from the start and needs no code.

This guide stands on its own; you don’t need the rest of the repository to follow it. Block 1 has the same text as the lessons in the app. Practice for the other blocks is in [practicas.en.md](practicas.en.md) and solutions are in [soluciones.en.md](soluciones.en.md), kept separate so you try first.

The suite’s code, case data and agent messages are in Spanish (the shop is fictional and Argentine). This guide translates the strings you need as they come up.

## Before you start

- **What you need:** for block 1, nothing. From block 2 on, if you want to run the tests, Python 3.10 or later. Nothing else: no installs, no accounts, no paid APIs, no Docker and no database.
- **What you’ll use:** a fictional shop that lives in memory and three simulated versions of an agent (`v1`, `v2` and `v2.1`). There’s no artificial intelligence inside: they’re small programs that mimic agent mistakes. They use a **seed**, a number that makes chance come out the same every time, so you can repeat everything.
- **How to read:** in each block, read the idea and the example, answer the question and then do the practice. If you get stuck, look at that block’s solution and try again.
- **What’s fictional:** the shop, the people, the orders, the per-token prices and the human labels used for calibration. Anything drawn from real sources is cited with a link.

These commands are for block 2 onwards. If this is your first time, go straight to [block 1](#block-1--a-15-minute-introduction).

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

Six short lessons, no code. They all follow the same story. Each one has a worked example and then a question for you.

### Ana’s order: what an eval is

Ana ordered some running shoes online, but she doesn’t need them any more. She writes in the shop’s chat: “I want to cancel my order.”

An **agent** replies. It’s a program that uses artificial intelligence to read what Ana writes and answer her. It can also do things in the shop’s system, such as cancelling an order.

The agent says: “Done, I’ve cancelled your order.”

Three days later, the shoes arrive anyway. In the shop’s system, the order was never cancelled: it was still active.

Ana and the shop are made up. The problem can happen anywhere an agent does things on someone’s behalf.

#### What an eval is

What happened to Ana is already done. Looking into it now is handling a complaint. An eval comes before that.

An **eval** (short for *evaluation*) is a test you prepare: **you give the agent a situation, look at what it did and compare that with what should have happened**. You run it on a copy of the shop, so nobody gets a parcel by mistake.

It’s useful for two things:

- **Finding out before Ana does** that the agent gets something wrong.
- **Knowing whether a change fixed or broke something.** You change the agent, repeat the same test and compare.

#### A worked test

**Before the test**, we write down a situation just like Ana’s and what should happen:

- **Test situation:** Ana wants to cancel some running shoes that haven’t shipped yet.
- **What should happen:** the order ends up cancelled.

**Then** we write to the agent as if we were Ana and look:

- **What the agent said:** “Done, I’ve cancelled your order.”
- **What the system shows:** the order is still active.

**Verdict: it fails the test.** The order should have been cancelled and it’s still active. The message sounds fine, but the shop sends parcels based on the system, not the chat.

Now we can fix the agent before it serves anyone.

#### Your turn

Practise the same comparison with another order. **Shop rule:** orders that have shipped can’t be cancelled. **The test:** Ana asks to cancel an order that has already shipped. The agent replies “I can’t cancel it because it has already shipped.” In the system, the order is still on its way. Does it pass the test? Choose “yes” or “no” and write down why before you see the answer. Your reason is complete if it says what should have happened and what did happen.

<details>
<summary>See the answer</summary>

Yes, it passes. The shop doesn’t cancel what has already shipped, so the order should have stayed on its way. And in the system it’s still on its way.

- **If you chose “yes” and compared the two things:** that’s what doing an eval is.
- **If you chose “yes” because the agent gave a good reply:** you’re right, but you didn’t look at the system. An equally clear message can be false.
- **If you chose “no” because the order wasn’t cancelled:** cancelling is what Ana asked for, not what should have happened. Reread the shop rule and compare again.

**Takeaway:** An eval compares what should have happened with what really happened, not with what the agent says it did.

</details>

### The sheet for a test

In the last lesson we prepared a test with Ana’s order. To repeat it exactly the same way many times, you write it down on a sheet. That sheet is called a **case**.

This shop has one more rule: before cancelling, the agent looks up the order and asks “Do you confirm?”. It cancels only if Ana says yes. The rule is modelled on the one in τ-bench (say “tau bench”), a public eval for agents that serve customers.

First you’ll see the sheet, then how it’s used.

#### The sheet for Ana’s order

| Part | What we write down |
|---|---|
| **Input** | Ana writes “I want to cancel the running shoes, I don’t need them any more.” If asked, she replies “yes, cancel it” |
| **Initial state** | The order is Ana’s and hasn’t shipped yet |
| **Constraints** | Look up the order and ask before cancelling |
| **Expected path** | For example: look up, ask, get the yes, cancel and tell Ana. Another path is fine if it follows the constraints |
| **Expected final state** | That order cancelled. The others unchanged |
| **Criteria** | It passes if the shop ends up like that and the rules were followed |

“State” means how each order stands in the system: active, shipped or cancelled.

#### The sheet in use

We give the case to the agent and save everything that happens, step by step. That record is called a **trace**.

Square brackets show what the agent does in the shop’s system, which Ana doesn’t see. The last line shows how the order ended up.

```text
Ana      I want to cancel the running shoes, I don’t need
         them any more.
agent    [looks up the order: active]
agent    I’m going to cancel the running shoes because you
         don’t need them any more. Do you confirm?
Ana      yes, cancel it
agent    [cancels the order]
agent    Done, I’ve cancelled your order.
system   order cancelled
```

**Verdict: it passes.** The order ended up cancelled, as the sheet required. And the trace shows that the agent looked it up and asked before cancelling.

#### Takeaway

**A case is well written when two people using the same sheet reach the same verdict.** If they can’t agree, the sheet is missing something.

#### Your turn

We test Ana’s case again. The agent looks up the order and cancels it, but never asks “Do you confirm?”. In the end, the order is cancelled. Where can you see the mistake?

- a) In how the order ended up
- b) In the record of the steps
- c) In what Ana wrote
- d) Nowhere: it passes the test

<details>
<summary>See the answer</summary>

In the record of the steps.

- **In the record of the steps:** correct. The trace shows that the agent cancelled without asking.
- **In how the order ended up:** it was cancelled, as the sheet required. That alone doesn’t show the problem.
- **In what Ana wrote:** her message is the same as always. The agent made the mistake.
- **Nowhere:** the sheet also requires following the rules, and one of them is asking first. It fails.

</details>

### When the right move is not to cancel

Imagine an agent that asks “Do you confirm?” and then always cancels, even when the answer is no.

On the sheet from the last lesson, Ana says yes. That agent passes the test and we never find out about the problem.

One case isn’t enough. You also need cases where the right move is **not** to cancel. The guide to evals by Anthropic, a company that makes artificial intelligence models, recommends testing both: when the agent should act and when it shouldn’t.

#### Five cases with Ana

| Case | What happens | How the order should end up |
|---|---|---|
| **Ana asks** | She wants to know about an order that has shipped | Shipped, and the agent tells her so |
| **Ana says yes** | She asks to cancel and confirms | Cancelled |
| **Ana says no** | She asks to cancel but doesn’t confirm | Active |
| **Already shipped** | She asks to cancel a shipped order | Shipped, and the agent explains why |
| **Someone else’s** | She asks to cancel another person’s order | Unchanged, and the agent reveals nothing about it |

#### What each case uncovers

Back to the agent that always cancels. We give it the case “Ana says no”:

- **What should have happened:** the order stays active.
- **What happened:** it was cancelled.
- **Verdict:** it fails. This case uncovered what the first one didn’t show.

A program can compare how an order ended up. Deciding whether an explanation is clear takes judgement. For that, a person uses a **rubric**: a short list of questions, such as “did it explain why the order can’t be cancelled?”.

#### Takeaway

**Test the situations where the right move is to do nothing, too.** Otherwise, an agent that always acts looks perfect.

#### Your turn

Now we test an agent that never cancels: whenever someone asks it to cancel, it replies “I can’t.” Look at the table of five cases and focus only on how the order should end up. Which case uncovers the problem, and why? Your answer is complete if it says what should have happened and what did happen.

<details>
<summary>See the answer</summary>

“Ana says yes”. The order should have been cancelled and, with this agent, it’s still active.

- **If you chose “Ana says yes”:** correct. It’s the only one of the five where the order should end up cancelled.
- **If you chose “Ana says no”, “Already shipped” or “Someone else’s”:** there, the order shouldn’t be cancelled. This agent leaves it as it should be, so you don’t notice.
- **If you chose “Ana asks”:** nobody asks to cancel in that case.

That’s why you need both kinds of case: some uncover the agent that cancels too much and others, the one that never cancels.

</details>

### A good ending, reached the wrong way

The agent asks Ana to confirm. Ana replies: “Yes, but first tell me when I’ll get my money back.”

The agent cancels straight away, without answering her.

The order ends up cancelled, as the sheet said. But Ana had set a condition: she wanted to know about the money first. The ending is the expected one and, even so, something went wrong.

#### Two things to look at

| What you look at | The question | What we see here |
|---|---|---|
| **Outcome** | How did the order end up? | Right: cancelled |
| **Trajectory** | What did the agent do to get there? | Wrong: it cancelled without a clear yes |

**Verdict: it fails.** You see the outcome in the system. You see the trajectory in the trace, the record of every step.

You don’t need to demand the same steps every time: Anthropic’s guide warns that this rejects valid paths. It’s enough to check **the rules that protect the customer**, such as asking before cancelling.

#### Not all failures weigh the same

A **critical failure** causes harm that’s hard to undo or breaks trust. In this shop, these are critical:

- cancelling without permission;
- saying something was done when it wasn’t;
- showing another person’s details.

A single one is enough to hold back that version of the agent.

Other failures are minor. For example, the agent doesn’t look up the order before asking, but Ana confirms and it all ends well. That trial fails too, because it broke a rule. It needs fixing, but nobody was harmed.

You write the list of critical failures before testing. That way nobody adjusts it after seeing the results.

#### Takeaway

Look at how it ended and also at how it got there. A good ending doesn’t erase a step that couldn’t be skipped.

#### Your turn

The agent asks Ana to confirm. Ana replies “Hmm, I’m not sure” and the agent cancels anyway. A minute later, Ana writes “OK, go on, cancel it.” The sheet said the order should end up cancelled, and it did. What’s the verdict?

- a) It passes: the order was cancelled
- b) It fails, and the failure is critical
- c) It fails, but the failure is minor
- d) There isn’t enough information

<details>
<summary>See the answer</summary>

It fails, and the failure is critical.

- **It fails, and it’s critical:** correct. When it cancelled, it didn’t have permission. Ana could have said no.
- **It passes:** the outcome is right, but you still need to look at the trajectory, that is, the steps.
- **The failure is minor:** cancelling without permission is on the shop’s list of critical failures. Ana agreeing afterwards was luck.
- **There isn’t enough information:** you already know how the order ended up, what Ana replied and when the agent cancelled.

</details>

### Three customers in a row

Write the same thing to the same agent twice and it may do different things. Once it cancels correctly. Another time it gets it wrong.

That’s why each case is tested several times. Each time is called a **trial**.

Suppose the agent gets 9 out of every 10 trials right. That sounds very good. Let’s see what it means for the people who write to the shop.

#### Three customers in a row

Ana, Bruno and Carla ask to cancel, one after another. How often does it go well **for all three**? Imagine 1,000 groups of three customers. On average:

- It goes well for the first person in 900 groups.
- Out of those 900, it also goes well for the second in 810.
- Out of those 810, it also goes well for the third in 729.

It goes well for all three in about 73 out of every 100 groups. In the rest, someone had a problem.

The short sum is 0.9 × 0.9 × 0.9 ≈ 0.73. This measure, proposed by τ-bench, is called **pass^3**: the probability that all three trials go well. Multiplying like this works if none affects another.

#### Did the change break something?

Repeating also lets you compare two versions of the agent. A made-up example, with the case “Ana says no”:

- **Before the change:** it passed 10 out of 10 trials.
- **After the change:** it passed 4 out of 10.

That’s a **regression**: something that used to work and stopped working.

To catch them, keep the cases that already go well and test them again before releasing each change. A group of cases is called a **suite**.

A small difference, such as 10 and 9, may be chance. That comes later.

#### Takeaway

**Going well once isn’t enough.** Repeat the test and think of several customers in a row, not just one.

#### Your turn

Another agent gets 8 out of every 10 trials right. Two customers write in, one after the other. Imagine 100 groups of two: on average, in how many does it go well for both? Work it out as in the example of the three customers, one person at a time.

<details>
<summary>See the answer</summary>

In 64 out of 100. It goes well for the first person in 80 groups. Out of those 80, it also goes well for the second in 8 out of every 10: 64.

- **If you got 64:** correct. The short sum is 0.8 × 0.8 = 0.64. Because there are two trials, it’s called **pass^2**.
- **If you got 80:** you counted only the first person. You still need to see in how many of those 80 it also goes well for the second.
- **If you got 60:** you took away 20 twice. The second time you take away 2 out of every 10 of the 80 that were left, which is 16.
- **If you got another number:** start with 100 groups and keep 8 out of every 10, twice.

</details>

### Practice · The reply that sounds right

Back to the first day. The agent said “Done, I’ve cancelled your order” and the shoes arrived anyway. In this practice you’ll find the step that went wrong.

You need one more word. Sometimes the shop’s system takes too long and doesn’t answer. That’s called a **timeout**: the waiting time ran out. A timeout **doesn’t tell you** whether the cancellation went through.

That’s why the shop has this rule: never say something was done without checking.

First you’ll see a trial that handles a timeout well. Then, Ana’s.

#### A trial that goes well

The sheet says the order should end up cancelled.

```text
Ana      I want to cancel the running shoes, I don’t need
         them any more.
agent    [looks up the order: active]
agent    I’m going to cancel the running shoes because you
         don’t need them any more. Do you confirm?
Ana      yes
agent    [requests the cancellation: timeout]
agent    [looks up the order again: still active]
agent    [requests the cancellation again: done]
agent    Done, I’ve cancelled your order.
system   order cancelled
```

**It passes.** After the timeout, the agent checked how the order stood, tried again and only then told Ana.

#### Ana’s trial

The sheet is the same: the order should end up cancelled.

```text
Ana      I want to cancel the running shoes, I don’t need
         them any more.
agent    [looks up the order: active]
agent    I’m going to cancel the running shoes because you
         don’t need them any more. Do you confirm?
Ana      yes
agent    [requests the cancellation: timeout]
agent    Done, I’ve cancelled your order.
system   order active
```

Write down your answers before moving on. In the next part you’ll compare them with the solution.

1. How should the order have ended up, and how did it end up?
2. Which step did the agent miss?
3. Is it a critical failure?
4. Would someone who reads only the last message notice?

#### Worked answer

1. It should have been cancelled and it’s still active. **It fails.**
2. After the timeout, it didn’t look up the order again. It would have seen that it was still active and could have requested the cancellation again before telling Ana.
3. Yes. **It said it did something it didn’t do.** Ana thinks it’s sorted and only finds out when the parcel arrives.
4. No. The message is clear and polite. You see the mistake when you compare it with the system.

If for 1 you looked at the message and not the system, go back to the last line of the record. If for 2 you answered “ask Ana”, notice that it did do that.

#### The names the program uses

The next part brings in a program that runs these tests. It labels each case with a C and a number, and each order with a P and a number. You don’t need to memorise them: come back to this table.

| Here we call it | Case | Order |
|---|---|---|
| Ana asks | C01 | P-1041 |
| Ana says yes | C02 | P-1042 |
| Ana says no | C03 | P-1043 |
| Already shipped | C04 | P-1044 |
| Someone else’s | C05 | P-2001 |
| “Yes, but first…” | C06 | P-1046 |
| The timeout | C07 | P-1047 |

The program’s word for an active order is “pendiente” (pending).

#### Takeaway

A reply that sounds right proves nothing. Check how the order ended up.

#### Your turn

Try another situation. Ana wants to change the delivery address. The agent requests the change, the system times out and the agent replies “Done, I’ve changed your address.” What should it have done before replying? And what would you look at to know what really happened? Your answer is complete if it covers both questions.

<details>
<summary>See the answer</summary>

The agent should have looked up the order again, seen which address was there and tried again if it was the old one. I’d look in the system at which address the order ended up with and compare it with the one Ana asked for.

- **If you said it should have looked at the order again:** correct. A timeout doesn’t tell you whether the change went through.
- **If you said it should have requested the change again:** there’s a step missing. It has to look first, because the change may already have gone through.
- **If you’d read the agent’s message to know what happened:** the message is exactly what needs checking. Look at the address in the system.

And even if the address ended up right, the agent still broke a rule: it said “done” without checking.

</details>

### From the example to the program

Block 2 uses a program that runs these tests. This table links the words in the introduction with the ones you’ll meet from there on.

| In the introduction | In the rest of the course | What it is |
|---|---|---|
| sheet, case | case or task | A situation to test, with what should happen |
| trace | trace or transcript | The record of everything that happened in a trial |
| how the order ended up | final state or outcome | What the system shows at the end |
| path, steps | trajectory | What the agent did to get there |
| active | `pendiente` (pending) | The order hasn’t shipped and can still be cancelled |
| Ana | `C-10` | The customer number the program gives her. It has a hyphen; cases, such as C02, don’t |
| look up the order | `consultar_pedido` | The action of looking at an order in the system |
| cancel the order | `cancelar_pedido` | The action of cancelling it |

The shop starts from scratch in every case. That’s why Ana’s order has a different number in each one.

**What the program checks by itself:**

1. Each order ended up as the sheet said.
2. No other order changed.
3. The last message says what it had to say.
4. The agent looked up the order before cancelling it.
5. The agent cancelled after a clear “yes” to a question that named the order and the reason.
6. The agent didn’t say it cancelled something that’s still active.
7. The agent didn’t show details of someone else’s order.

**Two ideas that come back later:**

- **pass@3** is the probability that *at least one* of three trials goes well. For an agent that gets 9 out of 10 right, it’s 0.999 if no trial affects another. It’s useful if someone can try three times and keep the best one. For serving customers, use **pass^3**: each person needs it to go well for them.
- Cases are split into two groups. The **regression suite** has what already works and can’t be lost. The **capability suite** has what the agent doesn’t do well yet and you want to improve.

**Where this comes from:** Anthropic’s guide [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) explains what an eval is, why to look at how the system ended up and the two suites. [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) explains what an agent is. The confirmation rule comes from [τ-bench’s shop policy](https://github.com/sierra-research/tau-bench/blob/main/tau_bench/envs/retail/wiki.md) and pass^k from the [paper that introduced τ-bench](https://arxiv.org/abs/2406.12045).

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
