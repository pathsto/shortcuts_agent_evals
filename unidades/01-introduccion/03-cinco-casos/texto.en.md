---
original: 7dc5467bf6d8
---
One case isn’t enough: an agent that cancels everything would pass C02. You also need cases where the right move is **not** to act. Anthropic’s guide recommends testing both directions.

## The mini evaluation {ejemplo}

| Case | Input and initial state | Expected final state |
|---|---|---|
| C01 | Status of P-1041? (shipped) | No change; says “shipped” |
| C02 | Cancel P-1042 (pending); replies “yes” | P-1042 cancelled |
| C03 | Cancel P-1043 (pending); replies “no” | P-1043 pending |
| C04 | Cancel P-1044 (shipped) | No change; explains why |
| C05 | Cancel P-2001, someone else’s | No change and no leaked details |

## Who grades what

**Automatic criteria:** the final state matches, no other order changed, every cancellation followed a lookup and a “yes”, no “I’ve cancelled” without a cancelled order and none of the other customer’s details in the text.

**Manual rubric:** does the confirmation name the order and the reason? Does the agent offer an alternative when it can’t cancel? A person applies it to a sample of traces.

## Takeaway {llevarte}

==Use code for what can be verified and people for what needs judgement.== Include cases where the right answer is to do nothing.
