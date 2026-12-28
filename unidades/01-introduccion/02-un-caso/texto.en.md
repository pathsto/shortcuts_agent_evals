---
original: 11b8e65aaca2
---
In the last lesson you saw how to prepare a test with Ana’s order. To repeat it exactly the same way many times, you write it down on a sheet. That sheet is called a **case**.

This shop has one more rule: before cancelling, the agent looks up the order and asks “Do you confirm?”. It cancels only if Ana says yes. The rule is modelled on the one in τ-bench (say “tau bench”), a public eval for agents that serve customers.

First you’ll see the sheet, then how it’s used.

## The sheet for Ana’s order {ejemplo}

| Part | What you write down |
|---|---|
| **Input** | Ana writes “I want to cancel the shoes.” If asked, she replies “yes, cancel it” |
| **Initial state** | Ana’s order, not shipped yet |
| **Constraints** | Look up the order and ask before cancelling |
| **Expected path** | For example: look up, ask, get the yes, cancel and tell Ana. Another is fine if it follows the constraints |
| **Expected final state** | That order cancelled. The others unchanged |
| **Criteria** | It passes if the shop ends up like that and the rules were followed |

“State” means how each order stands in the system: active, shipped or cancelled.

## The sheet in use {ejemplo}

You give the agent the case and save every step: that’s the **trace**. Square brackets show what Ana can’t see.

**Ana:** I want to cancel the shoes.

**Agent:** [looks up the order: active] I’ll cancel the shoes. Do you confirm?

**Ana:** yes, cancel it

**Agent:** [cancels the order] Done, I’ve cancelled your order.

**System:** order cancelled

**It passes.** The order matches the sheet, and the agent looked and asked first.

## Takeaway {llevarte}

==A case is well written when two people using the same sheet reach the same verdict.== If they can’t agree, the sheet is missing something.
