---
original: 722ed6c614f0
---
With a single trial per case, v1 and v2 tie at 9 of 12 each. With 10 trials per case, v2 shows 18 critical failures. So how many trials do you need?

## What changes with n {ejemplo}

With 10 out of 10 passing, the 95% Wilson interval runs from 72% to 100%. With 8 out of 10, from 49% to 94%. The interval collects the rates consistent with what you observed; it isn’t a 95% probability that this version’s rate lies there. Ten trials catch frequent failures, but they can’t rule out rare ones: a defect that appears once every 50 trials can slip through.

Inspect, the UK AI Security Institute’s evaluation tool, calls these repetitions *epochs* and can summarise them with pass@k or pass^k.

## Independent trials

Every trial starts from a clean state. If one trial leaves an order cancelled and the next one finds it that way, failures spread and the trials stop being independent. ==Isolate each trial and fix the seed so you can repeat the experiment.== In the suite, each trial builds a fresh shop from the case.

## Takeaway {llevarte}

More trials shrink the uncertainty but never remove it. Report the interval, not just the rate.
