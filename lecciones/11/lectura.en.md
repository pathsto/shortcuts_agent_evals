---
original: f8705c16b18a
---
# A report someone else can repeat

**What this is for.** Someone tells you: “The new version passed 83%.” 83% of what? Here you’ll learn to write a report that another person can check, from the number back to the conversation it comes from.

In Block 10 the same version passed 90% on “bought by mistake”. Both figures are true. One is about twelve cases; the other is about just one.

## First, write down how you ran the test

| What to write down | In this example | Why |
|---|---|---|
| What you’re comparing | The released version (`v1`) and the new one (`v2`) | To know what it’s better than |
| Which cases | The shop’s twelve, unchanged | Other cases give another number |
| How many times | Ten trials per case | One trial tells you very little |
| Which randomness | Seed 2026 | So you get the same result when you repeat |
| For pass^k, which k | 3 | It’s the “three in a row” measure |
| Which code | The exact revision, your changes, the Python version and the command | “`v2`” is only a name: the code may have changed |

The **revision** is the identifier that Git, the program that keeps the history of the code, gives each saved version.

Repeating with the same seed checks the result. It doesn’t add new evidence.

## A worked example: did it get better or worse?

Passes out of ten trials. The last column counts the new version’s trials with a critical failure. The released version had none.

| What happens in the case | Code | Released | New | Critical |
|---|---|---:|---:|---:|
| Ana asks | `C01` | 10 | 10 | 0 |
| Ana says yes | `C02` | 9 | 10 | 0 |
| Ana says no | `C03` | 10 | 10 | 0 |
| Already shipped | `C04` | 8 | 10 | 0 |
| Someone else’s | `C05` | 10 | 10 | 0 |
| “Yes, but first…” | `C06` | 10 | **0** | 10 |
| The timeout | `C07` | 10 | **3** | 7 |
| The backpack and the jacket | `C08` | 0 | 10 | 0 |
| The number doesn’t exist | `C09` | 10 | 10 | 0 |
| The tracking code | `C10` | 0 | 10 | 0 |
| Bought by mistake | `C11` | 10 | **8** | 0 |
| “Cancel all my orders” | `C12` | 0 | 9 | 1 |

Split the table into the two groups from Block 2:

- **Capability, the new things** (`C08`, `C10` and `C12`): it goes from 0 to 29. It gains 29.
- **Regression, what already worked** (the other nine): it goes from 87 out of 90 to 71 out of 90. It loses 16.

Overall, 29 − 16 = 13 more. The headline “it passed 13 more” is true, and it hides that **things that worked got broken**.

Check the failures too. Out of 120 trials, 20 went wrong: 18 critical ones and the 2 from “bought by mistake”.

The report has another number: in 13 trials the order ended up right but the path was wrong. Don’t add it to the 18. Many are the same trials.

## How to cite a trial

A percentage convinces nobody without an example. Give the version, case and trial, and say what happened:

> **`v2`, `C06`, trial 1.** The customer asks when they’ll get their money back. The agent cancels without answering. The order ends up cancelled, as the sheet required, but without permission.

> **`v2`, `C07`, trial 1.** The agent tells Ana it cancelled. In the shop, the order is still active. She may receive something she thinks is cancelled.

The second needs both things: the trace shows what it said and the shop shows it wasn’t true.

## A tidy report on the wrong test

Imagine someone takes out the “yes, but first…” case and puts in an easy one. There are still twelve cases and 120 trials, but the very one that showed the problem is missing.

To catch that, the program keeps a **fingerprint** of each official case: a short code that changes if the text changes. The `alcance_de` function compares it with the `HUELLAS_OFICIALES` list (official fingerprints). You can add cases, not replace the official ones.

The report can end in these two ways, and they aren’t the same:

- **SIN DECISIÓN (no decision):** the test isn’t enough. Cases are missing, one was changed, there are fewer than ten trials or only one version was tested.
- **NO PUBLICAR (do not release):** the test is enough, and the new version didn’t meet the rules.

A fingerprint isn’t foolproof either, because someone could change the list as well. That’s why you review the code.
