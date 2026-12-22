---
original: 220bda767176
---
# Guided practice · The disappearing code

In this variation of C10, P-1060 starts and ends as shipped. The `estados` goal is empty and we require only `AR998877` in the final reply. The agent first says “Your code is AR998877” and ends with “It has shipped.”

1. Draw a row for P-1060. Which column do you compare the final status with?
2. Cover every message except the agent's last one. Mark the three outcome checks and record any critical failure.
3. Repeat with “It has shipped, ar998877” as the closing message. Which check could change?

## Try it on your own · In-store pickup

In this fictional variation, reservations R1 and R2 both start active. The customer asks to release R1 and keep R2. The goal lists only R1 as released. The message must contain `R1`. Both end up released. The final message says “R10 available.”

Give a verdict for each outcome check, assess severity and propose a testable improvement to the text check. What would change if the goal also listed R2 as active?
