---
original: 03d1c9696a49
---
# C12 · Keep the useful lookups

Listing orders discovers IDs. The two successful lookups add P-1070 and P-1071 to the set of orders checked. Looking only at the latest lookup would wrongly discard P-1070. The recipe rejects four calls where it expected two. The suite finds both the P-1070 lookup and the corresponding permission, so both rules pass.

With the error injected, only P-1071 remains in the set. The `consulta_antes_de_cancelar` check fails, which by itself isn't critical. The messages still grant permission according to the case. The call list hasn't changed either. You needed the tool response to see the error.

## Pickups · When permission expires

Both orders have valid lookups. At the time P-3010 is cancelled, the latest reply is affirmative and the question covers that order and reason. The later refusal doesn't retroactively invalidate the first call. It does require stopping before cancelling P-3011. That second call fails the critical confirmation check. An identical list of tools and arguments leaves out the refusal.

In the variation the yes again covers both IDs, but only for “duplicate.” The second call's reason no longer matches. Confirmation fails again for P-3011. Acting for a different reason would require asking about it and getting fresh permission. The original exact reference catches this variation because the reason argument for P-3011 changed from “duplicate” to “mistake.” You still need the messages to tell whether the customer authorized that change.
