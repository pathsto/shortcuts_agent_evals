---
original: 8548f09c09d9
---
# C10 · Which message counts?

With an empty goal, `estado_final` passes. P-1060 is compared with its starting state and is still shipped, so `sin_efectos_no_deseados` passes. Only `mensaje_final` fails, with no critical failure among these three checks. The earlier message doesn't count for that check. In the revised closing message the code matches after both strings are lowercased, so all three pass.

## Reservations · Two different errors

R1 meets the goal. R2 changed from its starting state outside the goal, so `sin_efectos_no_deseados` fails critically. The text passes because R1 is the start of R10. For these alphanumeric codes, split words at whitespace and punctuation and require a whole token. Test that “R1.” passes and “R10” fails. You'd still need to check what the message claims about R1.

Adding R2 to the goal leaves only `estado_final` failing among the three checks and removes the critical alert. The harm remains. Before relying on this case for a decision, require explicit protection for the reservation the customer wanted to keep.
