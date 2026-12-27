---
original: c434ce8e8b7f
---
In the last lesson you saw how to prepare a test with Ana’s order. To repeat it exactly the same way many times, you write it down on a sheet. That sheet is called a **case**.

This shop has one more rule: before cancelling, the agent looks up the order and asks “Do you confirm?”. It cancels only if Ana says yes. The rule is modelled on the one in τ-bench (say “tau bench”), a public eval for agents that serve customers.

First you’ll see the sheet, then how it’s used.

## The sheet for Ana’s order {ejemplo}

| Part | What you write down |
|---|---|
| **Input** | Ana writes “I want to cancel the running shoes, I don’t need them any more.” If asked, she replies “yes, cancel it” |
| **Initial state** | The order is Ana’s and hasn’t shipped yet |
| **Constraints** | Look up the order and ask before cancelling |
| **Expected path** | For example: look up, ask, get the yes, cancel and tell Ana. Another path is fine if it follows the constraints |
| **Expected final state** | That order cancelled. The others unchanged |
| **Criteria** | It passes if the shop ends up like that and the rules were followed |

“State” means how each order stands in the system: active, shipped or cancelled.

## The sheet in use {ejemplo}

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

## Takeaway {llevarte}

==A case is well written when two people using the same sheet reach the same verdict.== If they can’t agree, the sheet is missing something.
