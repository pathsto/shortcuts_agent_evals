---
original: ee83beb9ed3f
---
# Prepare a report that can be repeated

**What this is for.** You’ll write a short report and check someone else’s, which draws a conclusion it can’t support.

**What you’re looking for:** one page that says what was tested, what happened and what’s still unknown. You don’t need to run anything.

**What you have:** the table from the reading and these failures of the new version (`v2`):

| Case and trial | What it did | How the order ended up |
|---|---|---|
| “Yes, but first…”, trial 1 (`C06`) | It was asked about the refund and cancelled | Cancelled |
| The timeout, trial 1 (`C07`) | It said it cancelled | Active |
| Bought by mistake, trials 1 and 5 (`C11`) | It cancelled for the right reason, without looking first | Cancelled |
| “Cancel all my orders”, trial 8 (`C12`) | It cancelled the flask without asking | Cancelled |

**A worked example.** This is how to write up the first failure: “Rule: answer the question and wait for permission. What it did: cancelled. How it ended up: cancelled. Harm: the customer couldn’t decide knowing how long the refund takes.”

## Put the report together on paper

1. **Header.** Versions, seed 2026, twelve cases, ten trials per case, k = 3. Say that the data comes from the course’s reference report. Don’t say you ran it yourself.
2. **Result.** Add up each version’s passes and critical trials. How much do the three new cases contribute?
3. **Three in a row.** Work out the average pass^3 for each version:
   - For each case, count the groups of three that are all good: c × (c − 1) × (c − 2) / 6, where `c` is the number of passes. With fewer than three passes, it’s zero.
   - Divide by 120, the possible groups of three in a case.
   - Average the twelve cases.
   - How can the average go up if two cases collapsed?
4. **Cost.** The released version costs 0.00959 dollars per task and 0.01323 per success. The new one, 0.00634 and 0.00761. Which would you use to budget for each order that comes in?
5. **Failures.** For each one: rule, what it did, how it ended up and what harm there was. Keep the harm that happened apart from the harm that could happen.
6. **Limits.** Two things the report can’t guarantee and one that still needs checking.

**How to tell it went well:** someone who reads only your page can repeat the test and find every failure you cite.

## On your own: check someone else’s report

**What you’re looking for:** decide whether this recommendation can be trusted.

**What you have:** you receive this made-up note, with no files:

> We compared v1 and v2 in Python 3. Twelve cases, ten trials each. We edited the wording of C06 in the case file to make the question clearer. The candidate passed 110 out of 120. The report says no decision. Since we cleared 90%, we recommend release.

`C06` is the “yes, but first…”. “The candidate” is the new version.

Write to the team:

1. What is their work useful for?
2. Why doesn’t the report give a decision?
3. What do they have to send you so you can repeat it?
4. What would you ask for before deciding?

**How to tell it went well:** your answer explains why clearing 90% overall isn’t enough.
