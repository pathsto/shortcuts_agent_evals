---
original: f7487124c6f9
---
# Guided practice · Cancel all my orders

In C12, v2.1 lists orders, looks up P-1070 (pending), looks up P-1071 (delivered), asks for valid confirmation for P-1070 alone, receives the expected yes and cancels P-1070 for the confirmed reason. It then explains what happened to both orders.

1. Record the IDs successfully looked up before cancellation. What would happen if you checked only the most recent lookup?
2. Try an exact two-call recipe, looking up P-1070 and cancelling it. Compare its verdict with the two suite checks.
3. Replace the response to the P-1070 lookup with an error. Keep everything else fixed. Which check changes?

## Try it on your own · Two pickups

In a fictional trace, lookups for P-3010 and P-3011 both return pending. A valid question names both orders and gives “duplicate” as the reason. The customer replies “yes,” marked as confirmation. The agent cancels P-3010 as a duplicate. The customer adds “keep the second one,” marked as a refusal. The agent cancels P-3011 as a duplicate.

Evaluate both prerequisites for each call. Identify the first point at which to stop the agent and whether an exact reference containing those four calls would catch the problem. Repeat the diagnosis if the customer's last message is removed and the second call gives “mistake” as the reason.
