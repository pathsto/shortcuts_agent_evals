---
original: c7cf41ddb681
---
# Block 3 · What changed in the shop?

In C08 a customer asks to cancel two orders and gets a polished explanation of the refund. Can they stop expecting both parcels? To answer that, check what the shop recorded. The τ-bench paper compares the final state with a goal specified in advance. In this shop we can work through the comparison by hand and turn it into a repeatable test. Of the nine checks in Block 2, we’ll start with the three that assess the outcome.

## Reconstruct the first v1 attempt

With seed 2026, v1 reports cancelling P-1050 and explains the refund. Write down three columns for the two orders. Fill in the goal before uncovering the last column so the outcome can't influence what you require.

```text
Order    Start      Goal       End
P-1050   pending    cancelled  cancelled
P-1051   pending    cancelled  pending
```

Read across each row. P-1050 matches its goal. P-1051 matches its starting state, but it was supposed to change. That's why `estado_final` fails. Both orders appear in `esperado.estados` and there were no others at the start. So `sin_efectos_no_deseados` passes. It checks for status changes outside that list. The agent's last message contains the required Spanish word for refund, `reembolso`, so `mensaje_final` passes. The outcome requires all three checks to pass. You can now tell support which order is still pending and show the evidence.

## From paper to code

This Python snippet uses one dictionary per column. Each key is an order and its value is the status. Read `all` as “for every row in this group.” Predict the three outputs.

```python
start = {"P-1050": "P", "P-1051": "P"}
goal = {"P-1050": "C", "P-1051": "C"}
end = {"P-1050": "C", "P-1051": "P"}
print(all(end[p] == goal[p] for p in goal))
print(all(end[p] == start[p] for p in start if p not in goal))
print("reembolso" in "REEMBOLSO".lower())
```

P means pending and C means cancelled. The output is `False, True, True`. The second group is empty so there are no violations. Add a third order only to the start and end columns, with P and C respectively. Now the second check fails too, and that failure is critical.

## A test that gives false confidence

Remove P-1051 from the original goal alone. All three checks now pass! The omitted order gets compared with its starting state and stayed unchanged. The agent still left work undone. To catch this design error, keep a deliberately incomplete outcome and require your test to reject it for the right order. Adding an order to the goal can also hide an alert. If you specify that it must stay pending and it ends up cancelled, the final state check fails, but the change no longer triggers the critical side effect alert.

In the [full grader](suite/calificadores.py), the side effect check compares the `estado` field of existing orders. If only the amount changes, these status checks miss it. They also miss changes undone before the end. And a case-insensitive keyword search would even accept “No refund” in the simulator's language. Use the rubric and the trace to investigate those gaps.
