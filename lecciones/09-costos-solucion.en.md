---
original: a3b24601af8e
---
# Guided: which question each limit answers

**The steps.** That’s three more steps: 1,200 × 3 = 3,600 tokens. They cost 3,600 × 3 / 1,000,000 = **0.0108 dollars** more for that trial.

**The limit.**

1. 0.01460 / 0.00959 ≈ **1.52**. It doesn’t meet 1.25.
2. With 1.55 it would.
3. Since every trial passes, each success costs the same as each task: 0.01460. So 0.01460 / 0.01323 ≈ **1.10**, and it would meet the limit.

The rules control different things. One is what you spend on each order that comes in. The other is what you spend on each order resolved. Choose which to use before you see the results.

## Sorting returns

| Version | USD per task | USD per success | s per task | s per success |
|---|---:|---:|---:|---:|
| A | 0.08 | 0.1333 | 1.80 | 3.00 |
| B | 0.10 | 0.1111 | 2.25 | 2.50 |

For B, 20 and 450 are divided by 200 in the “per task” columns and by 180 in the “per success” ones.

**I recommend B.** Its cost per task is 0.10 / 0.08 = 1.25 times A’s: exactly at the limit, which counts. It uses 2.50 seconds per success, less than 2.6. A uses 3.00 and goes over.

**I wouldn’t promise the 95%.** The same total of 450 seconds can mean very different things:

- 180 requests of 2 seconds and 20 of 4.5: only 90% finish in time.
- 200 requests of 2.25 seconds: they all do.

You have to count the times one by one.

# Another practice: solution for the old photos

## 1. The two costs

The cost **per task** divides all the spending by all the trials:

```text
USD 160 / 80 attempted tasks = USD 2.00 per attempted task
```

```text
USD 240 / 80 attempted tasks = USD 3.00 per attempted task
```

The cost **per success** divides that same spending by the ones that went well:

```text
USD 160 / 40 successes = USD 4.00 per success
```

```text
USD 240 / 64 successes = USD 3.75 per success
```

It isn’t known how many different photos ended up catalogued. So this is the cost per trial that went well, not per photo.

## 2. Why the order changes

Per task, A is cheaper: 2.00 against 3.00. Per success, B is cheaper: 3.75 against 4.00. A gets it right half the time and B eight times out of ten:

```text
A’s success rate = 40 / 80 = 0.50 = 50%
B’s success rate = 64 / 80 = 0.80 = 80%
```

You can also check it with `cost per task / success rate`:

```text
A: USD 2.00 per task / 0.50 = USD 4.00 per success
B: USD 3.00 per task / 0.80 = USD 3.75 per success
```

B spends 1.5 times what A spends (240 / 160), but has 1.6 times as many successes (64 / 40). The bill is shared among more successes.

## 3. The reviews and the recommendation

First, how many trials went wrong:

```text
A: 80 attempted tasks − 40 successes = 40 failed tasks
B: 80 attempted tasks − 64 successes = 16 failed tasks
```

Then, what it costs to review them:

```text
A: 40 failed tasks × USD 5 per failed task = USD 200
B: 16 failed tasks × USD 5 per failed task = USD 80
```

And the total:

```text
A: USD 160 for the agent + USD 200 for review = USD 360
B: USD 240 for the agent +  USD 80 for review = USD 320
```

**I recommend B.** A goes over budget (360 is more than 330) and B fits (320). Since only one fits, there’s no need to break a tie on price.

If you want to check it another way, this is the cost per success with the reviews included:

```text
A: USD 360 / 40 successes = USD 9.00 per success
B: USD 320 / 64 successes = USD 5.00 per success
```

## 4. A piece of data that would change the decision

For example, what it costs to review a mistake. If it were **2 USD** instead of 5:

```text
A: USD 160 + 40 × USD 2 = USD 240
B: USD 240 + 16 × USD 2 = USD 272
```

Both would fit and A would be cheaper: 240 against 272. I’d recommend A, even though B is still cheaper per success.

At what price does each one win? If `r` is the cost of each review, A spends less when:

```text
160 + 40r < 240 + 16r
24r < 80
r < 10/3 USD ≈ 3.33 USD
```

At 10/3 they tie. You check the budget separately: if reviews were very expensive, neither might fit.

## 5. If there were no successes

I’d write the spending, the trials, “0 successes” and **“cost per success: undefined”**. Saying “0 USD per success” would make it look as if resolving one were free.

## If you got a different answer

- **“A, because 2.00 is less than 3.00.”** That tells you what it costs to try. The 40 and 16 mistakes, and the 5 USD for each review, are missing.
- **“B, because 3.75 is less than 4.00.”** You picked the right version, but that reason isn’t enough: it leaves out the reviews. With reviews at 2 USD, B still wins per success and A is the better choice.
- **“I took the money spent on mistakes off the bill.”** Mistakes are paid for too. The bill is the same in both sums; the divisor changes.
- **“I charged one review per photo.”** There’s one for each trial that went wrong, even if that photo goes well later.

## Table for checking your answer

| What to look at | Achieved | Partly | Not yet |
|---|---|---|---|
| Cost per task | A = 2.00 and B = 3.00 USD, with the whole bill and 80 trials | One version right, or the unit is missing | You divided by the successes or took the mistakes off the bill |
| Cost per success | A = 4.00 and B = 3.75 USD, with the whole bill and 40 and 64 successes | One value right, or a copying slip | You divided only the spending on successes, or divided by 80 |
| Why the order changes | Both orders, explained with 50% and 80%, or with 1.5 times the spending and 1.6 times the successes | Both orders, without saying why | One order is missing, or you only repeat which number is smaller |
| Decision | 40 and 16 mistakes, 200 and 80 USD in reviews, 360 and 320 USD in total; B, because it fits in 330 | B, with some of those sums | You decided on a single quotient or charged one review per photo |
| A piece of data that changes the decision | Any change where a sum shows a different recommendation, checking both against the budget. It’s also fine if neither fits | You name the data, but the sum is incomplete | You say it could change, without saying what |
| Zero successes | “Undefined”, keeping the spending and the trials | You say it can’t be divided, but not how to report it | You put 0 USD per success or drop the spending |
