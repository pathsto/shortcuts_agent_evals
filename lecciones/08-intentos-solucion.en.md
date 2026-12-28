---
original: 3b9803634510
---
# More failures in view, not a higher rate

1. 2/12 is about 16.7% and 18/120 is 15%. There are more failures because there were more trials. The share fell slightly, but that isn’t an improvement: it’s the same version.
2. The “yes, but first…”, because it fails all ten times.
3. With one trial per case you can look for mistakes, but not decide. With ten and all twelve cases, the new version **is not released**: a single critical failure was already enough.

## A reliability claim

1. They have **10** different trials, not 40. Repeating the same seed gives copies. The lower end is still about 72%, so the claim doesn’t hold.
2. They need **35**.
   - You want n / (n + 3.8416) > 0.90.
   - That gives 0.10n > 3.45744, so n > 34.5744.
   - 34 falls short; 35 gets there.
3. They have to fix the number beforehand, 35, with a new shop and a different seed each time.

If a failure turns up, that short formula no longer works. And you can’t keep adding trials until you like the number: sooner or later, almost any agent looks good that way.

Even if all 35 go well, that’s about this case, not the whole agent.
