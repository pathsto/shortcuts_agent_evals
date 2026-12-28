---
original: 8e2cfedab4d3
---
# Guided: move the limit on paper

**What this is for.** You’ll see how a few extra steps change the cost, and how the decision depends on which cost you look at.

**What you’re looking for:** whether a variant of the agent meets the cost limit.

**A worked example.** Reading 1,000 more tokens, at 3 dollars per million, costs 1,000 × 3 / 1,000,000 = 0.003 dollars.

**Part one: the steps.** The variant reads 1,200 instruction tokens at each step. A trial goes from two steps to five. How much more does it cost, counting only the rereading of the instructions?

**Part two: the limit.** It passes all 120 trials and meets the other rules.

| | Per task (USD) | Per success (USD) |
|---|---:|---:|
| Released (`v1`) | 0.00959 | 0.01323 |
| Variant | 0.01460 | Work it out |

1. Divide the variant’s cost per task by the released version’s. Does it meet the 1.25 limit? Exactly 1.25 counts. Compare before rounding.
2. What if the limit were 1.55?
3. What if the 1.25 limit applied to the cost per success?

**How to tell it went well:** you can say which question each limit answers, as well as whether it’s met.

## On your own: sorting returns

**What you’re looking for:** recommend one of two versions of an agent that sorts return requests.

**What you have:** made-up data. Both process the same 200 requests and neither has critical failures.

| Version | Total spending (USD) | Passed | Total time |
|---|---:|---:|---:|
| A, the current one | 16 | 120 | 360 s |
| B | 20 | 180 | 450 s |

**The limits:** spending per task can be up to 1.25 times A’s, and work per success up to 2.6 seconds.

1. Work out cost and time, per task and per success, for each version.
2. Recommend one, based on both limits.
3. Can you promise that 95% of the requests will finish in 2.6 seconds or less?

**How to tell it went well:** your table has eight numbers, and for 3 you explain what data is missing or what the data you have shows.

# Another practice: old photos in a library

**What you’re looking for:** decide which of two versions is the better choice when each mistake also costs a person’s work.

**The situation.** Some libraries use an agent to catalogue historical photos. A trial goes well if the record it writes has the right date, author and place. Everything is made up, and these versions A and B aren’t the ones from the returns.

**What you have:** both versions were given the same photos.

| Version | Trials | Successes | Total agent cost (USD) |
|---|---:|---:|---:|
| A | 80 | 40 | 160 |
| B | 80 | 64 | 240 |

- The total cost includes every trial: the ones that went well, the ones that didn’t and the repeats. That’s why 80 counts trials, not photos.
- A person reviews each trial that goes wrong, and that costs **5 USD**. It’s charged even if another trial with the same photo goes well later. It isn’t in the table.
- **Budget:** up to **330 USD** per version, adding the agent and the reviews. Of the versions that fit, you pick the cheapest.

## Questions

1. Work out the cost per task and the cost per success for each version. Write down what you divide by what.
2. Order the versions from cheapest to most expensive by each cost. Why does the order change?
3. Add the reviews and recommend a version.
4. Pick one piece of data that would change your recommendation if it were different. Show it with a sum.
5. What would you write as the cost per success if a version had none?

Use two decimals for the costs per task and per success. Round only at the end.

**How to tell it went well:** the recommendation comes from comparing the totals with 330, not from a single quotient. The solution has a table for checking your answer.
