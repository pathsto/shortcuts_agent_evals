---
original: 3c0510d65350
---
# More recorded failures, not a higher rate

2/12 is about 16.7% and 18/120 is 15%. The count rose but the observed proportion fell slightly. This doesn’t demonstrate an improvement: even the version stayed the same. I’d start with C06 because v2 fails critically on all ten attempts. One attempt per case supports diagnosis only. With ten and the full comparison, the suite rejects v2. Even one critical failure exceeds the limit of zero.

## Count distinct observations

There are ten distinct simulations, not forty. The lower bound remains near 72%. For a new batch we require n / (n + 3.8416) > 0.90. Multiply by the positive denominator and subtract 0.90n to get 0.10n > 3.45744. So n > 34.5744: you need 35 independent attempts.

Fix the batch size at 35 before starting, reset the state and use distinct seeds. If a failure occurs, the simplified formula no longer applies. Don’t keep adding attempts until the interval looks good: that stopping rule changes how you can interpret coverage. Even a perfect result only addresses this case.
