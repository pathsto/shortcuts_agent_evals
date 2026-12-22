---
original: adc528d39a34
---
# Judge with final state · From agreement to risk

The rows are (11, 0) and (3, 6). The judge passes 14 trials and fails 6. Expected agreement is (11 × 14 + 9 × 6) / 400 = 0.52. There are 11 + 6 = 17 matches with A. Observed agreement is 17/20 = 0.85. Kappa is (0.85 − 0.52) / (1 − 0.52) = 0.6875 ≈ 0.69, higher than the text judge’s.

The judge lets through 3 of the 9 trials A failed. They involve a conditional yes in C06, a skipped lookup in C11 and missing confirmation in C12. Given that the judge missed one in three failures in this sample, I’d keep an independent trajectory check.

## Solution · The same percentage hides opposite decisions

**X** agrees on the first 8 and wrongly approves 9 and 10. Observed agreement = 8/10 = 0.80. Expected agreement = 0.8 × 1 + 0.2 × 0 = 0.80. Kappa = (0.80 − 0.80) / 0.20 = 0. Shuffling ten approvals leaves the result unchanged. In this sample, X lets both payments that should have been stopped go through.

**Y** agrees on 1 through 6 and on rejections 9 and 10. It wrongly rejects 7 and 8. Observed agreement = 8/10 = 0.80. Expected agreement = 0.8 × 0.6 + 0.2 × 0.4 = 0.56. Kappa = (0.80 − 0.56) / 0.44 ≈ 0.55.

I would test Y to move trials 7 through 10 to the front of the review queue. That catches both unauthorized payments at the cost of reviewing two valid refunds as well. X offers no way to rank the queue. I would keep an independent authorization check before releasing any payment. Y faced only two unauthorized cases. Before expanding its role, I would collect more trials without permission and measure how many it lets through in a fresh sample.

Once you’ve tried the exercise, run this command from the project root to check the store calculations and see the disagreements. It prints the results in Spanish for the twenty store samples and excludes the fictional refunds.

```sh
python3 suite/calibrar.py --mostrar
```
