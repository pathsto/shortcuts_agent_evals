---
original: cc5378a86b1a
---
# “Cancel all my orders”

1. It had looked at both: the flask and the T-shirt. If you counted only the last one, you’d think it cancelled the flask without looking.
2. The exact two-step test fails it, because it took four actions in the shop and the test expected two. But it meets both rules: it looked at the flask and had a yes to cancel it. The test is what’s wrong.
3. “Look at the order before cancelling” (`consulta_antes_de_cancelar`) is no longer met: a lookup that returned an error doesn’t count. It isn’t a critical failure. The permission is still there. Notice that the list of actions is the same; to see the problem you have to look at what the shop answered.

## A change of mind

1. **The black order.** It had looked at it and had permission. What the customer says later doesn’t change what was already authorised. **The blue order.** It had looked at it, but the last thing the customer said was to keep it. It had no permission: that’s a critical failure.
2. After step 5 and before step 6.
3. No. The four actions are the expected ones. “Keep the second one” is in a message, and that test doesn’t read messages.
4. With the change, the yes in step 3 is once again the last thing the customer said. But it was a yes to cancelling as a “duplicate”, not as a “mistake”. The blue order still lacks permission for that reason: the agent would have to ask again. The test that compares actions does notice something now, because the reason is different. It still can’t tell you whether the customer accepted the change; for that you have to read the messages.
