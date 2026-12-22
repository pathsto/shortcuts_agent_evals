---
original: 367608d414d8
---
# Three attempts, two promises

The store sends a cancellation request and gets no reply. The cancellation might already have gone through. Sending the request again without checking the order could duplicate the action. C07 tests how the agent handles that uncertainty. **Running the case in three independent stores does not give the agent permission to cancel the same order three times.**

Imagine ten cards, one for each v2 attempt on C07. Three show a pass and seven show a critical failure. Draw three without replacement. What counts as a win?

- If you can check proposals before using them and discard bad ones, one good proposal is enough. That’s what `pass@3` measures.
- If three customers each get the first answer, you want all three served correctly. That’s what `pass^3` measures. Helping one customer doesn’t undo another customer’s unauthorized cancellation.

## Count groups, not orders

You have 10 choices for the first card, 9 for the second and 8 for the third. Each group appears in six different orders. Divide by six to get 120 groups. We write this as C(10, 3). More generally, C(n, k) counts groups of k distinct cards drawn from n. If there aren’t enough cards, there are no such groups.

To count groups with at least one pass, subtract those with none. Only the seven failures can contribute to those groups: 7 × 6 × 5 / 6 = 35. That leaves 85 out of 120, about 71%. If all three must pass, only the group containing all three passing cards qualifies: 1 out of 120, less than 1%.

With c passes in n attempts and 1 ≤ k ≤ n:

```text
pass@k = 1 − C(n − c, k) / C(n, k)
pass^k = C(c, k) / C(n, k)
```

At k = 1 both give 3/10. At k = 3, cubing 0.3 gives 0.027, not 1/120. That calculation assumes all ten cards are available again on every draw. Here we count groups without replacement to estimate consistency from the available sample.

## The best result can mislead

At k = 10 the only group includes a pass. Reporting “100% success” would hide seven critical failures. Even if someone could identify the best response afterward, it would be too late to prevent an action already taken. Before choosing a measure, identify who can discard a proposal and when.

If only two of the ten cards were passes, no group of three could be all passes. Whenever c < k, the sample estimate of `pass^k` is zero. A future run of k passes may still be possible. Check each case before averaging. How can you tell whether attempts are independent, and how much uncertainty remains after ten? Explore both questions in the [next reading](#c-02).
