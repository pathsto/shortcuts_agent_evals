---
original: e0a010f0eae7
---
With several trials per case, pass@k and pass^k are estimated using combinations. If c out of n trials succeeded:

- pass@k = 1 − C(n − c, k) / C(n, k), from Chen and colleagues (2021).
- pass^k = C(c, k) / C(n, k), from τ-bench (2024).

C(n, k) = n! / (k! × (n − k)!) is the number of ways to choose k trials out of n. For example, C(10, 3) = (10 × 9 × 8) / (3 × 2 × 1) = 120. If k is greater than c, C(c, k) = 0.

## C07 on v2 {ejemplo}

v2 passes 3 of 10 trials on C07.

pass@3 = 1 − C(7, 3) / C(10, 3) = 1 − 35/120 ≈ 0.71.

pass^3 = C(3, 3) / C(10, 3) = 1/120 ≈ 0.008.

The same version looks acceptable if one good trial is enough, and dreadful if every customer needs their own trial to work.

## Which to use

In customer service, every conversation is a different person: ==pass^k measures the promise that it works every time==. pass@k suits cases where someone picks from several attempts, as with generated code. Anthropic’s guide shows that as k grows, pass@k rises and pass^k falls.

## Takeaway {llevarte}

Choose the metric according to who pays for a failed trial.
