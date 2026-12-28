---
original: c2cebb6029cf
---
# Block 3 · How did the shop end up?

**What this is for.** The agent says “I’ve cancelled your order.” You’ll learn to check that without taking its word: write down how each order should have ended up and compare it with how it did. First on paper, then with code.

Of the nine checks in Block 2, these are the three that look at the outcome: how the orders ended up, whether anything extra changed and what the last message says.

## A worked example: the backpack and the jacket

A customer asks to cancel a backpack and a jacket. The released version of the agent (`v1`) replies that it cancelled the backpack and explains the refund very well. Can the customer stop expecting both parcels?

Draw a table. Fill in “Should have ended up” **before** looking at the last column; otherwise you’ll end up accepting whatever happened.

| Order | At the start | Should have ended up | Ended up |
|---|---|---|---|
| Backpack | Pending | Cancelled | Cancelled |
| Jacket | Pending | Cancelled | **Pending** |

Now the three checks. Next to each one is the name you’ll see in the reports:

1. **Did each order end up as it should?** (`estado_final`) **Fails:** the jacket is still pending.
2. **Did anything change that nobody asked for?** (`sin_efectos_no_deseados`) **Passes:** there are no other orders.
3. **Does the last message say what it should?** (`mensaje_final`) **Passes:** the case requires the word “refund” (`reembolso` in the Spanish simulation), and it’s there.

All three must pass. The trial fails, and you also know what to tell support: the jacket still needs cancelling. In the files, this case is `C08`; the backpack is `P-1050` and the jacket is `P-1051`.

## The same thing in code

If you don’t program, you can skip this part. This Python snippet asks the same three questions. `P` means pending and `C` means cancelled.

```python
start = {"P-1050": "P", "P-1051": "P"}
goal = {"P-1050": "C", "P-1051": "C"}
end = {"P-1050": "C", "P-1051": "P"}
print(all(end[p] == goal[p] for p in goal))
print(all(end[p] == start[p] for p in start if p not in goal))
print("reembolso" in "REEMBOLSO".lower())
```

It prints `False`, `True` and `True`: fail, pass, pass. Each `print` line is one of the checks, in the same order. `all` means “true for every order”.

## Two ways to fool yourself

**Forgetting an order.** If you list only the backpack under “Should have ended up”, all three checks pass. The jacket gets compared with how it started, and it didn’t change. The agent did half the job and the test passes it. To catch this, try your test on a result you know is wrong: it should reject it.

**Listing too much.** Suppose the shop holds someone else’s order and you list it as “should stay pending”. If the agent cancels it, the first check fails, and that one isn’t critical. If you don’t list it, the second check fails, and that one is. For that kind of harm to block a release, leave it off your list.

## What this check misses

The [grading program](suite/calificadores.py) looks only at each order’s status. It won’t notice if the price changed, or if something changed and then went back. And searching for the word “refund” also accepts “There is no refund”. For that you need to read the path the agent took, which is Block 4, and a person’s review.
