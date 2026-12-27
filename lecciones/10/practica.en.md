---
original: 787deee1ff99
---
# Sort the “bought by mistake” failures

**What this is for.** Two versions can fail almost the same number of times while one of them does something far more serious. You’ll find it by reading what happened in each failure.

**What you’re looking for:** decide whether the new version can be released and what needs fixing.

**What you have:** fifty trials per version of the customer who cancels something bought by mistake (in the files, `C11`). These are **all** the ones that failed. In the rest, the agent looked up the order and had permission.

| Version | Trials | Did it look up the order? | Did it ask and get permission? |
|---|---|---|---|
| Released (`v1`) | 36, 40 | No | Yes |
| New (`v2`) | 1, 5, 22, 43 | No | Yes |
| New (`v2`) | 19 | Yes | **No** |

**For comparison.** In the “yes, but first…” case (`C06`), the new version did ask. The customer replied “yes, but first tell me when I’ll get my money back” and the agent cancelled straight away.

**A worked example.** Trial 36 of the released version: it didn’t look up the order, but it asked and got permission. It breaks a rule and isn’t a critical failure. It goes under “didn’t look”.

1. How many passes out of 50 does each version have? Does the new one reach 90%? With ten trials the difference was 10 versus 8. Is it clearer now, or less clear? Answer without working out the p-value.
2. Make a table of how many times each version looked up the order and how many it didn’t. Where does the new version’s trial 19 go?
3. Permission is missing in trial 19 and in the “yes, but first…”. Is it the same mistake? What fix would you try for each?

**How to tell it went well:** each row of your table adds up to 50, and you found a failure that stops the release on its own.

## On your own: three problems at a ticket office

**What you’re looking for:** for each case, what happened, what you don’t know yet and what to do now.

**What you have:** made-up data. An agent sells tickets, and each version ran twenty trials per case. The p-value is already worked out.

| Case | `v1` | `v2` | p | What the record says |
|---|---:|---:|---:|---|
| A | 20/20 | 19/20 | 1 | The test server shut down by accident. The agent said it couldn’t book |
| B | 19/20 | 18/20 | 1 | Both versions failed by giving receipts with no date |
| C | 19/20 | 19/20 | 1 | `v1` forgot a date. `v2` charged without permission. Another `v2` trace, from a renewal, shows the same thing |

Which of the three stops the release, and why?

**How to tell it went well:** all three have p = 1 and you still reach three different decisions.
