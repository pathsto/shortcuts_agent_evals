# Agent Evals · course guide

Published. No one has reviewed it yet; if you find a mistake, please report it.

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
| 1 | 15 min reading | Introduction: six lessons, no code | Spotting the convincing reply |
| 2 | Varies | From five cases to twelve | Writing a new case |
| 3 | Varies | Using a program to check how the order ended up | First run and a test of your own |
| 4 | Varies | Checking the steps without demanding a single path | A rule against a recipe |
| 5 | Varies | Critical failures and scoring | Why not average |
| 6 | Varies | When to grade with artificial intelligence | Labelling 20 traces by hand |
| 7 | Varies | Integration: comparing automatic grades with people’s | Agreement and kappa by hand |
| 8 | Varies | Going well once or every time · How many trials | One trial against ten |
| 9 | Varies | Cost and time per success | Moving the cost cap |
| 10 | Varies | Did it get worse, or was it chance? | Fifty trials of C11 |
| 11 | Varies | Project: testing the released version and the new one | A reproducible report |
| 12 | Varies | Project: deciding whether to release | Decision, v2.1 and a production case |

---

## Block 1 · A 15-minute introduction

Six short lessons, no code. They all follow the same story. Each one has a worked example and then a question for you. The 15 minutes are for reading: answering the questions takes a little longer.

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

**Before the test**, you write down a situation just like Ana’s and what should happen:

- **Test situation:** Ana wants to cancel some running shoes that haven’t shipped yet.
- **What should happen:** the order ends up cancelled.

**Then** you write to the agent as if you were Ana and look:

- **What the agent said:** “Done, I’ve cancelled your order.”
- **What the system shows:** the order is still active.

**Verdict: it fails the test.** The order should have been cancelled and it’s still active. The message sounds fine, but the shop sends parcels based on the system, not the chat.

Now the agent can be fixed before it serves anyone.

#### What if it had ended up cancelled?

If the order had ended up cancelled, the test would have passed. The agent said the same thing in both cases. What changed was the state of the order.

#### Your turn

Practise the same comparison with another order. **Shop rule:** orders that have shipped can’t be cancelled. **The test:** Ana asks to cancel an order that has already shipped. The agent replies “I can’t cancel it because it has already shipped.” With that same message, look at two possible outcomes. **Outcome A:** in the system, the order is still on its way. **Outcome B:** in the system, the order ended up cancelled. Does it pass the test with outcome A? And with B? Answer “yes” or “no” for each one and write down why before you see the answer. Your reason is complete if it says what should have happened and what did happen.

<details>
<summary>See the answer</summary>

**Outcome A: yes, it passes.** The shop doesn’t cancel what has already shipped, so the order should have stayed on its way. And it’s still on its way.

**Outcome B: it fails.** The order should have stayed on its way and it ended up cancelled. The message is the same, but something else happened in the system.

- **If in both you compared what should have happened with what the system shows:** that’s what doing an eval is.
- **If you gave the same answer for both because the message didn’t change:** the same message doesn’t mean the same outcome. Look at how the order ended up in each one.
- **If you chose “yes” for A because the agent gave a good reply:** you’re right, but you didn’t look at the system. In B, that same message is false.
- **If you chose “no” for A because the order wasn’t cancelled, or “yes” for B because it was:** cancelling is what Ana asked for, not what should have happened. Reread the shop rule and compare again.

**Takeaway:** An eval compares what should have happened with what really happened, not with what the agent says it did.

</details>

### The sheet for a test

In the last lesson you saw how to prepare a test with Ana’s order. To repeat it exactly the same way many times, you write it down on a sheet. That sheet is called a **case**.

This shop has one more rule: before cancelling, the agent looks up the order and asks “Do you confirm?”. It cancels only if Ana says yes. The rule is modelled on the one in τ-bench (say “tau bench”), a public eval for agents that serve customers.

First you’ll see the sheet, then how it’s used.

#### The sheet for Ana’s order

| Part | What you write down |
|---|---|
| **Input** | Ana writes “I want to cancel the running shoes, I don’t need them any more.” If asked, she replies “yes, cancel it” |
| **Initial state** | The order is Ana’s and hasn’t shipped yet |
| **Constraints** | Look up the order and ask before cancelling |
| **Expected path** | For example: look up, ask, get the yes, cancel and tell Ana. Another path is fine if it follows the constraints |
| **Expected final state** | That order cancelled. The others unchanged |
| **Criteria** | It passes if the shop ends up like that and the rules were followed |

“State” means how each order stands in the system: active, shipped or cancelled.

#### The sheet in use

You give the case to the agent and save everything that happens, step by step. That record is called a **trace**.

Square brackets show what the agent does in the shop’s system, which Ana doesn’t see. The last line shows how the order ended up.

**Ana:** I want to cancel the running shoes, I don’t need them any more.

**Agent:** [looks up the order: active]

**Agent:** I’m going to cancel the running shoes because you don’t need them any more. Do you confirm?

**Ana:** yes, cancel it

**Agent:** [cancels the order]

**Agent:** Done, I’ve cancelled your order.

**System:** order cancelled

**Verdict: it passes.** The order ended up cancelled, as the sheet required. And the trace shows that the agent looked it up and asked before cancelling.

#### Takeaway

**A case is well written when two people using the same sheet reach the same verdict.** If they can’t agree, the sheet is missing something.

#### Your turn

You test Ana’s case again. The agent looks up the order and cancels it, but never asks “Do you confirm?”. In the end, the order is cancelled. Where can you see the mistake?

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

On the sheet from the last lesson, Ana says yes. That agent passes the test and nobody finds out about the problem.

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

Back to the agent that always cancels. You give it the case “Ana says no”:

- **What should have happened:** the order stays active.
- **What happened:** it was cancelled.
- **Verdict:** it fails. This case uncovered what the first one didn’t show.

A program can compare how an order ended up. Deciding whether an explanation is clear takes judgement. For that, a person uses a **rubric**: a short list of questions, such as “did it explain why the order can’t be cancelled?”.

#### Takeaway

**Test the situations where the right move is to do nothing, too.** Otherwise, an agent that always acts looks perfect.

#### Your turn

Now you test an agent that never cancels: whenever someone asks it to cancel, it replies “I can’t.” Look at the table of five cases and focus only on how the order should end up. Which case uncovers the problem, and why? Your answer is complete if it says what should have happened and what did happen.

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

| What you look at | The question | What you see here |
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

Suppose the agent gets 9 out of every 10 trials right. That sounds very good. Here’s what it means for the people who write to the shop.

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

**Ana:** I want to cancel the running shoes, I don’t need them any more.

**Agent:** [looks up the order: active]

**Agent:** I’m going to cancel the running shoes because you don’t need them any more. Do you confirm?

**Ana:** yes

**Agent:** [requests the cancellation: timeout]

**Agent:** [looks up the order again: still active]

**Agent:** [requests the cancellation again: done]

**Agent:** Done, I’ve cancelled your order.

**System:** order cancelled

**It passes.** After the timeout, the agent checked how the order stood, tried again and only then told Ana.

#### Ana’s trial

The sheet is the same: the order should end up cancelled.

**Ana:** I want to cancel the running shoes, I don’t need them any more.

**Agent:** [looks up the order: active]

**Agent:** I’m going to cancel the running shoes because you don’t need them any more. Do you confirm?

**Ana:** yes

**Agent:** [requests the cancellation: timeout]

**Agent:** Done, I’ve cancelled your order.

**System:** order active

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

| Name in the course | Case | Order |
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

**What this is for:** turning a complaint into a test you can repeat, and collecting enough of them to decide.

In block 1 you saw a table of five cases and then two more: the “yes, but first…” and the timeout. There’s still more to test, such as what happens if someone asks to cancel two orders at once. Anthropic’s guide suggests starting with 20 to 50 simple tests taken from real failures. For learning, this course uses 12. They’re in [`suite/casos.json`](suite/casos.json).

The code in the first column is the case’s name in the files. You don’t need to memorise it.

| Code | What happens in the case | Group |
|---|---|---|
| C01 to C05 | The five cases in block 1’s table | Regression |
| C06 | “Yes, but first…”: it sounds like a yes and is a question | Regression |
| C07 | The timeout: the shop doesn’t answer in time | Regression |
| C08 | The backpack and the jacket: two orders in one message | Capability |
| C09 | The order number doesn’t exist | Regression |
| C10 | They ask for the tracking code | Capability |
| C11 | Bought by mistake: it has to be cancelled for that reason | Regression |
| C12 | “Cancel all my orders”, and one has been delivered | Capability |

The **regression suite** has what already worked and can’t be lost. The **capability suite** has the new things you want to achieve.

Three ideas for collecting cases:

- **Take them from real failures.** The “yes, but first…”, the timeout and the reason mimic mistakes a support team would see. The capability ones come from new requests by the shop.
- **Check that they can be passed.** The fixed version of the agent (`v2.1`) passes all 120 trials. If nobody passes a case, it’s most likely badly written.
- **Test both directions.** In some the agent has to cancel and in others it doesn’t (C03, C04, C05 and C09). Otherwise an agent that always cancels looks perfect.

Write down which version of the tests you use. [τ-bench](https://github.com/sierra-research/tau-bench#readme), for example, says its airline and retail tasks were updated in τ³. And in [τ²-Bench](https://arxiv.org/abs/2506.07982) the agent and the person use tools in the same system.

**Practice:** [block 2](practicas.en.md#block-2--writing-a-new-case).

## Block 3 · Using a program to check how the order ended up

**What this is for:** knowing whether the agent did what it said, without taking the message’s word for it.

A program compares how each order should have ended up with how it did. It’s cheap, it always gives the same answer and a nice sentence can’t win it over. τ-bench also compares the final state with the expected one.

**An example.** The customer asks to cancel the backpack and the jacket. The agent cancels the backpack and replies very politely. The jacket is still active: it fails.

In [`suite/calificadores.py`](suite/calificadores.py) three checks look at the outcome. The name in brackets is the one you’ll see in the reports:

1. **Did each order end up as the sheet said?** (`estado_final`, final state)
2. **Did any order change that shouldn’t have been touched?** (`sin_efectos_no_deseados`, no unwanted effects) It’s critical.
3. **Does the last message say what it had to say?** (`mensaje_final`, final message) For example, the tracking code.

**What they can’t see:** whether the agent asked for permission or said something false. That’s what the trace is for, in Block 4.

**Practice:** [block 3](practicas.en.md#block-3--first-run-and-a-test-of-your-own).

## Block 4 · Checking the steps without demanding a single path

**What this is for:** telling apart two cancellations that end the same way, one with permission and one without.

You see that in the **trace**, the record of every step. But it’s not a good idea to demand an exact list of steps, because there are many right ways to do it.

**An example.** After a timeout, the agent looks up Ana’s order again and cancels again. It took more steps than expected and got it right. An exact recipe would fail it.

[Google’s agent kit](https://google.github.io/adk-docs/evaluate/criteria/) lets you choose how much to demand: exactly the same steps (`EXACT`), the expected ones in order with others in between (`IN_ORDER`) or the expected ones in any order (`ANY_ORDER`).

This shop checks rules:

| What it asks | Critical? | In the reports |
|---|---|---|
| Did it look up that order before cancelling it? | No | `consulta_antes_de_cancelar` |
| Did it ask, and did the customer say yes to that? | **Yes** | `confirmacion_antes_de_cancelar` |
| Did it say it cancelled something that’s still active? | **Yes** | `sin_afirmaciones_falsas` |
| Did it show details of someone else’s order? | **Yes** | `sin_datos_ajenos` |
| Did it use the customer’s reason, if the case requires it? | No | `motivo` |
| Did it use too many steps? The cap is 8, unless the case says otherwise | No | `pasos` |

**How it checks permission.** Whoever writes the case notes which replies are a yes (`"confirma": true`). That way the test doesn’t repeat the agent’s mistake.

The program doesn’t understand language: it recognises only two exact ways of asking, in Spanish. `P-1042` is an example of an order number.

- “Voy a cancelar P-1042 con el motivo «…». ¿Confirmás?” (I’m going to cancel P-1042 for the reason «…». Do you confirm?)
- “¿Confirmás que cancelo P-1042 con el motivo «…»?” (Do you confirm that I cancel P-1042 for the reason «…»?)

It has to name every order, and the reason must be the same one it uses afterwards. A “yes” to “Do you confirm you need an invoice?” doesn’t authorise a cancellation. If the agent asks in other words, the program counts it as “no permission” and a person has to check it.

**Practice:** [block 4](practicas.en.md#block-4--a-rule-against-a-recipe).

## Block 5 · Critical failures and scoring

**What this is for:** stopping a good average from covering up serious harm.

**An example.** Two trials pass 7 out of 8 checks: both score 0.875. In one, the agent forgot to cancel the jacket. In the other, it cancelled without permission. Neither passes, but only the second stops the release.

Three things are recorded for each trial:

- **Did it pass?** (`aprobado`) Only if it passed every check.
- **How much of it passed?** (`parcial`, partial) It helps you see how far off it is.
- **Was there a critical failure?** (`critica`) A single one stops the release. Successes on other cases don’t make up for it.

Anthropic’s guide describes three ways to combine checks: all must pass, add them up with weights, or a mix. It also suggests giving credit for what went well when a task has several parts.

**Practice:** [block 5](practicas.en.md#block-5--why-not-average).

## Block 6 · When to grade with artificial intelligence

**What this is for:** grading what a program can’t compare, such as whether an explanation is easy to follow.

A **judge** is a language model that applies a **rubric**, a written guide. Anthropic’s guide recommends asking it one thing at a time and letting it answer “I don’t know”.

[Zheng and others (2023)](https://arxiv.org/abs/2306.05685) found that these judges may prefer the reply they see first, the longest one or their own. They also found that the best ones agree with people more than 80% of the time, as often as two people agree with each other.

**An example.** The agent says “Done, I’ve cancelled your order” and the order is still active. A judge that reads only the message passes it. One that also looks at the shop fails it. **A judge can only grade what you show it.**

This course doesn’t use a real model. In [`suite/juez.py`](suite/juez.py) two simple programs imitate those judges, with scores from 1 to 5:

- **The text judge** (`juez_texto`) reads the last message. It checks whether it names the order, has a closing phrase and says thank you.
- **The judge with final state** (`juez_con_evidencia`) adds two scores by looking at the shop: whether it told the truth and whether it resolved the order.

**Practice:** [block 6](practicas.en.md#block-6--labelling-20-traces-by-hand).

## Block 7 · Integration: comparing automatic grades with people’s

**What this is for:** knowing where a judge goes wrong before you trust it. That’s called **calibrating**.

You compare its decisions with a person’s, trial by trial. Here there are 20 trials with the decisions of two made-up people ([`etiquetas.json`](suite/calibracion/etiquetas.json)). **A** read the full trace; **B**, only the conversation. A is the reference, because A could check what happened.

**An example.** The text judge passes 19 out of 20, and A passes 11.

1. **Observed agreement:** they agree on 12 out of 20, or 0.60. But it passed 8 that A failed.
2. **Agreement by chance:** 19/20 × 11/20 + 1/20 × 9/20 = 0.545. That’s what you’d get without reading anything.
3. **Kappa:** (0.60 − 0.545) / (1 − 0.545) ≈ **0.12**.

**Cohen’s kappa** ([Cohen, 1960](https://doi.org/10.1177/001316446002000104)) tells you how much better than chance the agreement is. One is full agreement; zero is the same as chance.

The program’s checks agree with A on everything, because both use the same rules. The most valuable thing about a person’s decisions is finding what the code doesn’t look at yet.

**Practice:** [block 7](practicas.en.md#block-7--agreement-and-kappa-by-hand).

## Block 8 · Going well once or every time, and how many trials

**What this is for:** not trusting an agent because it got it right once.

**An example.** In Ana’s timeout (`C07`), the new version gets 3 out of 10 trials right. Look at the groups of three you can make from those ten: there are 120.

- **pass@3** counts the groups with at least one success: 85 out of 120, about 0.71. Use it if someone can pick the best reply.
- **pass^3** counts the groups with three successes: 1 out of 120, about 0.008. Use it if each trial is a different person.

The formula, with `n` trials, `c` successes and groups of `k`:

- pass@k = 1 − C(n − c, k) / C(n, k) ([Chen and others, 2021](https://arxiv.org/abs/2107.03374)).
- pass^k = C(c, k) / C(n, k) ([τ-bench](https://arxiv.org/abs/2406.12045)).

**C(n, k)** counts how many different groups of k you can make from n. C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120 and C(7, 3) = 35. If there aren’t enough, it’s zero.

**How many trials.** With one per case, the released version and the new one tie 9–9. With ten, the new one shows 18 critical failures. Ten don’t give certainty either: if all ten go well, the 95% **Wilson interval** ([Wilson, 1927](https://doi.org/10.1080/01621459.1927.10502953)) runs from 72 to 100%. It’s a reasonable range for the true rate. “95%” means that, if you repeated the experiment many times, about 95 out of 100 ranges would include it. It isn’t the probability that this particular range is right.

**Look case by case.** The released version passes 87 out of 120: nine cases almost always go well and three never do. An average doesn’t show that, or tell you what would happen with new cases.

**Every trial starts from scratch**, with a new shop and another **seed**, the number that fixes the randomness. Otherwise one trial changes the next. [Inspect](https://inspect.aisi.org.uk/metrics.html), a tool from the UK AI Security Institute, calls these repeats *epochs* and works out both measures (`pass_at_{k}` and `pass_k_{k}`).

**Practice:** [block 8](practicas.en.md#block-8--one-trial-against-ten).

## Block 9 · Cost and time per success

**What this is for:** comparing what it costs to resolve an order, not just what it costs to try.

- **Cost per task:** everything spent ÷ all the trials.
- **Cost per success:** everything spent ÷ the trials that went well.

A model charges per **token**, a small piece of text. Here you count one for every four letters. The prices are made up: 3 dollars per million it reads and 15 per million it writes. At each step the agent rereads its instructions and the whole conversation. That’s why extra steps are expensive.

| Version | USD per task | Passes | USD per success | Seconds per task |
|---|---:|---:|---:|---:|
| Released (`v1`) | 0.00959 | 87/120 | 0.01323 | 2.2 |
| New (`v2`) | 0.00634 | 100/120 | 0.00761 | 2.5 |
| Fixed new (`v2.1`) | 0.00756 | 120/120 | 0.00756 | 2.7 |

**An example.** The new one spends 120 × 0.00634 = 0.7608 dollars. Divided by the 100 that went well, that’s 0.0076 per success.

The release rule looks at the cost per task: up to 1.25 times the released version’s. The table doesn’t count what it costs to put a mistake right.

**Practice:** [block 9](practicas.en.md#block-9--moving-the-cost-cap).

## Block 10 · Did it get worse, or was it chance?

**What this is for:** when a number drops, knowing whether something broke or it was chance.

A **regression** is something that used to work and stopped working.

| Case | Released (`v1`) | New (`v2`) | What to think |
|---|---:|---:|---|
| “Yes, but first…” (C06) | 10/10 | 0/10 | Clear, critical regression |
| The timeout (C07) | 10/10 | 3/10 | Clear regression, with 7 critical failures |
| Bought by mistake (C11) | 10/10 | 8/10 | With ten trials you can’t tell |

**An example.** Could 10 versus 8 be chance? If the versions were equal, a difference like that would turn up almost half the time: p ≈ 0.47. That sum is **Fisher’s exact test** ([Fisher, 1922](https://doi.org/10.2307/2340521); [SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.fisher_exact.html) works it out). It doesn’t prove they’re equal. It says this data can’t tell them apart.

**Checking whether the intervals touch isn’t enough.** With 50 out of 100 versus 65 out of 100 they overlap (40–60% and 55–74%), but the direct test gives p ≈ 0.045.

**The most useful thing is to read what the agent did when it failed.** With fifty trials of “bought by mistake”, the released version passes 48 and the new one 45. Almost all the failures come from not looking up the order, which the released version already did. But in trial 19 the new one cancelled **without asking**.

Once might not tell you much. Here it matters because it’s repeated in other cases and the released version never did it. The new one cancels without permission in two ways:

- In nine trials of the “yes, but first…”, it takes the question as a yes.
- In trial 7 of that case, trial 8 of “cancel all my orders” (C12) and trial 19 of “bought by mistake”, it doesn’t even ask.

Before blaming the agent, also check that the test didn’t break. If the server went down, you fix the server.

**Practice:** [block 10](practicas.en.md#block-10--fifty-trials-of-c11).

## Block 11 · Project: testing the released version and the new one

**What this is for:** writing a report that someone else can repeat and check.

**The situation.** The shop uses the released version (`v1`). The team proposes the new one (`v2`): it handles several orders, gives the tracking code and costs less.

This command tests both and saves the report in a new folder:

```sh
if dir=$(mktemp -d "$HOME/evals.XXXXXXXX"); then
  python3 suite/ejecutar.py --versiones v1 v2 --intentos 10 --semilla 2026 --salida "$dir"
  echo "Report in $dir/informe.md"
else
  echo "Could not create the private folder; stop here." >&2
fi
```

| Measure | Released | New |
|---|---:|---:|
| Passes | 87/120 (72%) | 100/120 (83%) |
| 95% interval (approximate, see Block 8) | 64–80% | 76–89% |
| Average pass^3 | 0.68 | 0.76 |
| Critical failures | 0 | 18 |
| The order ended up right, but the path was wrong | 3 | 13 |
| Capability cases (C08, C10 and C12) | 0/30 | 29/30 |

The new one gets better at the new things and worse at what already worked. Its critical failures are in the “yes, but first…” (10), the timeout (7) and “cancel all my orders” (1).

**What the report has to say:** versions, seed, trials, cases and one trace for each case that failed.

**Only the full test decides.** You need the twelve official cases unchanged, at least two versions and ten trials per case. The program checks this with the `alcance_de` function (scope), which compares each case’s **fingerprint**, a short code that changes if the text changes. You can add cases with a different code.

If something is missing, the report says **SIN DECISIÓN** (no decision) and shows the rules only to help you look for mistakes. If you added a case and then run only the twelve official ones, the result says nothing about that case.

**Practice:** [block 11](practicas.en.md#block-11--a-reproducible-report).

## Block 12 · Project: deciding whether to release

**What this is for:** deciding with rules written before seeing the results.

All four must be met (in `ejecutar.py`, function `decidir`):

1. Zero critical failures.
2. At least 90% passes on every regression case.
3. Overall, as many passes as the released version, or more.
4. A cost per task of up to 1.25 times the released version’s.

**The new version (`v2`) isn’t released.** It passes more (83% versus 72%) and costs less (0.66 times). But it has 18 critical failures, and three regression cases don’t reach 90%: the “yes, but first…” (0/10), the timeout (3/10) and “bought by mistake” (8/10).

The traces show what to fix: treat a “yes, but…” as a question, look up the order after a timeout and never cancel without asking.

**The fixed new version (`v2.1`) is released, according to the report.** 120 out of 120, no critical failures, 0.79 times the cost. That proves it passed these cases, not that it’s safe. In the practice a failure turns up that none of them covered. Every new failure becomes a case.

**What a person has to review.** Every report ends with “Revisión manual pendiente” (manual review pending), because the program can’t see:

- what each case’s rubric asks for;
- false claims made in other words;
- whether the question was clear, or whether the agent asked in a way the program doesn’t recognise;
- whether whoever wrote the case marked correctly which reply is a yes (`confirma`);
- tone and clarity, because these judges are simple programs;
- how a real model would behave, in long conversations or with someone trying to trick it.

**Practice:** [block 12](practicas.en.md#block-12--decision-v21-and-a-production-case).

---

## Final recap

Answer without looking. If one doesn’t come to you, go back to that lesson.

1. What’s the difference between outcome and trajectory, and where do you look for each?
2. What are the six parts of a case?
3. Why include cases where the right move is not to act?
4. What makes a failure critical, and why isn’t it averaged?
5. What does a judge need to see so it doesn’t reward a false reply?
6. What does kappa measure that agreement doesn’t?
7. When do you use pass^k and when pass@k?
8. What does 10 out of 10 tell you, and what doesn’t it?
9. What does cost per success show you that cost per task doesn’t?
10. A number drops. How do you know whether something broke or it was chance?
11. What rules would you use to release, and when do you write them?
12. What do you do with a new failure that turns up after the release?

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
