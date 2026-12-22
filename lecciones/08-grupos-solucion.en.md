---
original: 484b9664ba74
---
# What one good result hides

On C11, two failures can’t fill a group of three. So `pass@3` is 1. There are 8 × 7 × 6 / 6 = 56 groups without a failure: `pass^3` is 56/120, about 47%. The other 64 groups mix passes and failures. The first criterion accepts them; the second rejects them.

Six attempts yield 15 groups of four: choosing the two left out gives 6 × 5 / 2 possibilities. For patches, `pass@4` is 1 because one failure can’t fill four slots. For support, `pass^4` is C(5, 4)/15 = 5/15, one third. Only groups that exclude the failure qualify.

Both calculations require at least four distinct attempts. Four would yield just one group, very little evidence. If tests can accept a bad patch, having a good one available doesn’t guarantee it gets selected. Evaluate the selected patch with an independent check as well.
