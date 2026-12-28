---
original: 32748f1a4a3a
---
# The disappearing code

1. The order started shipped and ended up shipped. The case doesn’t ask for any change, so you compare it with how it started.
2. **How the order ended up** (`estado_final`): passes. **Nothing else changed** (`sin_efectos_no_deseados`): passes. **The last message** (`mensaje_final`): fails, because “It has shipped” doesn’t contain the code. The first message doesn’t count for this check. None of these three is a critical failure.
3. Only the message check changes, and it now passes. The program ignores upper and lower case: `ar998877` and `AR998877` are the same to it.

## The two reservations

**1. The checks.** `R1` was released, as the case said: the first check passes. `R2` was released too, and nobody asked for that: the second check fails, and it’s critical. The third passes, and that’s the mistake in the test.

**2. The check that gets it wrong.** The program looks for `R1` and finds it inside `R10`. To fix it, split the message into words at spaces and punctuation and require one of them to be exactly `R1`. “R1.” should pass; “R10” should fail. You’d still need to check what the message says about that reservation.

**3. If the case also names `R2`.** Only the first check fails and the critical alert disappears. The customer lost the reservation all the same. Before using that case to decide on a release, make sure that losing a reservation the customer wanted to keep is still critical.
