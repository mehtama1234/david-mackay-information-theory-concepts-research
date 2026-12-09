# Why Fitting a Simpler Distribution Turns Hard Integration into Optimization

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** shape, simple, gap, bound, fit

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can you approximate a messy, uncomputable shape using a simple shape you can actually calculate?

Adding up every corner of a wild high-dimensional shape takes longer than the age of the universe. Instead, pick a simple shape whose totals are easy to compute and adjust it to shrink the gap to the real target. Every improvement tightens a guaranteed bound on the true total. If the simple shape is too rigid, a permanent gap remains.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Variational inference approximates an intractable posterior with a tractable family Q and minimizes the variational free energy.
2. **Why it helps:** Minimizing the free energy simultaneously shrinks the mismatch to the true posterior and gives a guaranteed lower bound on the intractable log evidence.
3. **Why that matters:** Exact marginalization requires summing over exponentially many hidden configurations, so turning integration into bounded optimization trades exactness for tractable runtime.
4. **Simple picture:** Fitting the snugest rubber glove over a lumpy rock so you can estimate the rock's volume quickly, knowing your glove estimate always bounds the true shape.
5. **What would disprove it:** If the chosen tractable family Q cannot represent correlations between variables, the tightest fit systematically underestimates uncertainty even at the global optimum.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Estimating the area of an irregular lake by fitting the largest rectangle that stays cleanly inside the shoreline.
- **Where the analogy breaks:** A rectangle inside a lake gives a pure geometric area bound, whereas variational bounds balance average energy against spread so the approximation does not collapse to a single point.
- **Boundary / counterexample:** Covers variational free energy from MacKay Ch. 33; tightness depends entirely on the expressiveness of the approximating family Q.
- **Transfer puzzle:** A speech recognizer cannot sum over all possible hidden word alignments in real time. How does replacing the exact sum with a simpler factored family speed up decoding? *Why does optimizing a factored family give a guaranteed bound, and what risk arises when hidden variables are strongly correlated?*
  - *Strong answer:* Explains that optimizing a tractable family avoids exponential summation while providing a lower bound on log evidence, at the cost of ignoring correlations and underestimating uncertainty.
  - *Common misconception:* Assumes minimizing the bound always recovers the exact true posterior.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Variational free energy** (The objective balancing expected energy and spread whose minimum tightens the bound on true evidence.), **Mean-field approximation** (A tractable family that assumes hidden variables are independent so expectations factor cleanly.)
- **Source:** `research/deep-surveys/variational-free-energy-bound.md` (SHA-256: `be2587093633a306…`)
- **What proof does not establish:** Covers variational free energy from MacKay Ch. 33; factored families cannot recover true posterior correlations.
