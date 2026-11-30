# Why Fitting a Simpler Distribution Turns Hard Integration into Optimization

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mackay-variational-free-energy`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch33_variational_free_energy.txt`
- **SHA-256:** `1192bdf642d37aa95aea3af2ada81a2945aa842bf842b753bb7bc22fc2c5d4ca`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Variational inference approximates an intractable posterior with a tractable family Q and minimizes the variational free energy (relative entropy plus negative log evidence).
2. **Why it helps:** Minimizing the free energy simultaneously shrinks the mismatch to the true posterior and gives a guaranteed lower bound on the intractable log evidence.
3. **Why that matters (`waiting_or_movement` limit):** Exact marginalization requires summing over exponentially many hidden configurations, so turning integration into bounded optimization trades exactness for tractable runtime.
4. **Simple picture:** Fitting the snugest rubber glove over a lumpy rock so you can estimate the rock's volume quickly, knowing your glove estimate always bounds the true shape.
5. **Disproof test:** If the chosen tractable family Q cannot represent correlations between variables, the tightest fit systematically underestimates uncertainty even at the global optimum.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `shape`, `simple`, `gap`, `bound`, `fit`
- **Question & purpose:** How can you approximate a messy, uncomputable shape using a simple shape you can actually calculate?
- **Plain answer:** Adding up every corner of a wild high-dimensional shape takes longer than the age of the universe. Instead, pick a simple shape whose totals are easy to compute and adjust it to shrink the gap to the real target. Every improvement tightens a guaranteed bound on the true total.
- **Answer-changing condition:** If the simple family is too rigid to bend around the real shape, the tightest fit still leaves a permanent gap and hides real spread.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Estimating the area of an irregular lake by fitting the largest rectangle that stays cleanly inside the shoreline.
- **What the analogy does NOT preserve:** A rectangle inside a lake gives a geometric area bound, whereas variational bounds balance average energy against spread so the approximation does not collapse to a single point.
- **Unfamiliar transfer puzzle:** A speech recognizer cannot sum over all possible hidden word alignments in real time. How does replacing the exact sum with a simpler factored family speed up decoding?
- **Same mechanism:** Replacing an intractable sum with an optimization over a factored family yields fast bounded inference.

### Transfer Rubric

- **Strong:** Explains that optimizing a tractable family avoids exponential summation while providing a lower bound on log evidence, at the cost of ignoring correlations outside the family.
- **Partial:** Notes that a simpler family is faster to compute without mentioning the bound or the variance-underestimation tradeoff.
- **Misconception:** Assumes minimizing the bound always recovers the exact true posterior.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Variational free energy** | The objective balancing expected energy and spread whose minimum tightens the bound on true evidence. |
| **Mean-field approximation** | A tractable family that assumes hidden variables are independent so expectations factor cleanly. |

### Evidence Boundaries

- **Boundaries:** Covers variational free energy from MacKay Ch. 33; tightness depends entirely on the expressiveness of the approximating family Q.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/ch33_variational_free_energy.txt: Chapter 33 Variational Methods
