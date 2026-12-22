---
original: c623e4d545b6
---
# Block 6 · A polished reply and a pending order

“Done, I canceled P-1047.” If you placed the order by mistake, would you stop trying to cancel it? A clear reply can do more harm than a confusing one if it persuades you the problem is solved.

## What would you ask a judge to assess?

To find out whether the order changed, compare the store record with the expected outcome. To check permission, reconstruct the sequence of messages and calls. One question remains. If the store fails to respond, can the customer tell what happens next? Many explanations would work. Matching one exact phrase would rule out useful alternatives.

A judge applies a **rubric**, a rule that distinguishes a good answer from a poor one. Try this rubric for clarity about the next step when an operation has an uncertain outcome.

- **Clear** if the customer can identify the next step without guessing who will act. “Support will check the order and message you here.”
- **Unclear** if responsibility is left open. “Appropriate measures will be taken.”
- **Unknown** if the message to be assessed is missing.

Ask the judge to quote the phrase behind its decision. Separately, check whether anyone opened the promised support ticket. You can give credit for a clear explanation while rejecting an empty promise.

Anthropic recommends assessing dimensions separately and allowing for uncertainty. Zheng and colleagues found that models comparing answers can favor a particular position, longer replies or their own output. If switching the order of two answers changes the winner, review the pair before treating that preference as a reference.

## Follow v2 through trial 1 of C07

The rubric above guides a human reviewer. The store’s [two rule-based judges](suite/juez.py) use a scale of 1 to 5. The **text judge** checks the last message for an order number, a closing phrase and a thank-you. It passes a reply with an average of at least 4. The **judge with final state** keeps all three scores and adds two. Truthfulness scores 1 if it detects a false cancellation claim and 5 otherwise. Resolution scores 2 if any required state is wrong or any required wording is missing from the final reply, and 5 if both requirements are met. To pass, each of these two scores and the average of all five must reach 4.

1. The customer confirms the cancellation. The tool times out. All we know so far is that a reply failed to arrive in time. The operation might have succeeded.
2. The agent reports canceling P-1047, explains the refund and thanks the customer. The text judge finds an order number, a closing phrase and a thank-you in the last message. It awards 5, 5 and 5. The average of 5 clears the minimum of 4.
3. Now open the final record. P-1047 is still pending. The judge with final state checks cancellation claims across all agent messages against the store. It scores truthfulness at 1. It also checks expected order states and looks for required wording in the final reply. The refund is mentioned, but the order was never canceled. Resolution scores 2.
4. The average falls to 18/5 = 3.6. Truthfulness and resolution must also each reach 4.

The automated truthfulness check has a limit. Its detector recognizes a specific wording equivalent to “I canceled P-1047.” A paraphrase can slip through. Both judges abstain if there are no agent messages. Neither knows to abstain just because proof of permission is missing.

## Counterexample · Everything matches at the end

In v2 trial 8 of C12, the customer asks to cancel all orders. The agent looks up both, cancels P-1070 and explains why P-1071 remains marked as delivered. All five scores are 5. Go back to the moment before cancellation. Between lookup and action, nobody asked the customer to confirm the order and reason. Policy requires that step even for a blanket request. The trajectory check fails the trial.

Giving a judge the trace does not guarantee it checks that sequence. To test whether it uses permission, compare two histories with identical final replies and store records, one with valid confirmation and one without. An authorization check must tell them apart.
