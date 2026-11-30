# Variational Methods, Free Energy & Forward vs. Reverse KL

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:variational-free-energy-kl-divergence`
- **Kind:** `course_concept`
- **Source:** `raw-material/ch33-variational-methods.txt`
- **SHA-256:** `cb03bf2f67d6267d7dffbcd1feea0ccf464db89febffc8b5b3ac1326dd84e6e3`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Approximate intractable posteriors P(x) by minimizing variational free energy F(Q) = D_KL(Q || P) - log Z over a tractable distribution family Q(x).
2. **Why it helps:** Since KL divergence is strictly nonnegative, minimizing F(Q) simultaneously pushes Q closer to P and supplies a guaranteed lower bound on log Z (evidence), converting impossible high-dimensional sums into deterministic optimization.
3. **Why that matters (`boundary_constraint` limit):** Bypasses the boundary_constraint of exponentially large partition-function sums while exposing the mode-seeking bias of reverse KL.
4. **Simple picture:** Wrapping a simple smooth oval around the tallest peak of a jagged mountain range lets you compute its volume easily, even if you miss smaller side peaks.
5. **Disproof test:** If minimizing D_KL(Q || P) over a unimodal Gaussian Q ever spread mass evenly across two widely separated modes of P instead of locking onto one mode, reverse-KL mode-seeking would be disproved.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `sum`, `simple`, `shape`, `gap`, `peak`
- **Question & purpose:** When exact probability sums have too many terms to compute, how does fitting a simpler shape give both an answer and a guaranteed bound?
- **Plain answer:** Exact inference often requires adding billions of terms, which no computer can finish. Instead, you pick a simple tractable shape and adjust it to minimize the free-energy gap to the true distribution. Because that gap can never drop below zero, every step tightens a guaranteed bound on the true answer. However, fitting a single simple shape tends to hug one main peak and ignore smaller peaks.
- **Answer-changing condition:** If the true distribution has one smooth peak that matches your chosen simple family, the approximation becomes nearly exact with almost zero gap.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Estimating the area of an irregular lake by fitting the largest rectangle inside it gives a fast guaranteed floor, though it misses narrow coves.
- **What the analogy does NOT preserve:** A rectangle inside a lake has hard geometric edges, whereas variational probability distributions overlap smoothly and penalize placing mass where true density is zero.
- **Unfamiliar transfer puzzle:** An engineer fits a single factorized Gaussian via reverse-KL variational inference to a two-humped posterior and reports tight confidence intervals around only one hump. Why did uncertainty look artificially small?
- **Same mechanism:** Minimizing D_KL(Q || P) heavily penalizes placing Q mass in the low-density valley between humps, forcing Q to lock onto one peak and systematically underestimate global variance.

### Transfer Rubric

- **Strong:** Identifies reverse-KL mode-seeking behavior (avoiding the zero-density valley between modes) as the cause of underestimating spread.
- **Partial:** Notes that a single Gaussian cannot fit two humps, without explaining why reverse KL locks onto one hump instead of covering both.
- **Misconception:** Assumes variational inference always averages across all modes symmetrically like forward KL.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Variational Free Energy F(Q) / ELBO** | The optimization score whose gap above the true answer equals the nonnegative KL mismatch. |
| **Reverse KL Mode-Seeking** | The tendency of D_KL(Q || P) to lock onto one peak rather than straddling empty valleys. |

### Evidence Boundaries

- **Boundaries:** MacKay Chapter 33 proves F(Q) >= -log Z for any Q; variational bounds can be loose if the chosen family Q lacks correlation structure.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/ch33-variational-methods.txt (MacKay Ch 33: Variational free energy, Gibbs inequality, mean-field Ising approximation)
