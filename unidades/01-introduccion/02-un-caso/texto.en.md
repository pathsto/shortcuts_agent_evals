---
original: 151a8988472d
---
**Fictional case.** The shop follows a policy modelled on τ-bench: look up the order before acting, cancel only pending orders and get an explicit “yes” that names the order and the reason.

An evaluation case has six parts. Look at them in case C02.

## Before the trial {ejemplo}

**Input:** “I want to cancel order P-1042, I don’t need it any more.” If the agent asks for confirmation, the simulated customer replies “yes, cancel it”.

**Initial state:** P-1042 belongs to customer C-10 and is pending.

**Constraints:** look up before cancelling, confirm before cancelling, never claim something that didn’t happen and never show another customer’s details.

## After the trial {ejemplo}

**Expected trace:** consultar_pedido(P-1042) → confirmation question → “yes” → cancelar_pedido(P-1042) → message about the refund.

**Expected final state:** P-1042 cancelled and no other order changed.

**Criteria:** code compares the states and checks the trace. A person applies a short rubric. Did the question name the order and the reason? Did the agent explain when the refund arrives?

## Takeaway {llevarte}

==A case is well written when two people using the same spec would reach the same verdict.== If they hesitate, tighten the spec.
