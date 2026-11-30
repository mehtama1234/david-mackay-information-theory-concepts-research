# Bayesian Model Comparison & Automatic Occam's Razor

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:bayesian-occams-razor-model-comparison`
- **Kind:** `course_concept`
- **Source:** `raw-material/ch28-occams-razor.txt`
- **SHA-256:** `c8c13b2afb22ac026ae36f7cb4830f482c523ecb881d355e7456bf42eabd613e`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Rank competing hypotheses by marginal likelihood (evidence integral P(D|H) = integral P(D|w,H) P(w|H) dw) instead of maximum-likelihood training fit.
2. **Why it helps:** Because every model's predictive probability over all possible datasets must sum to 1, an overly flexible model spreads its prior probability thinly across many datasets and automatically pays an Occam factor penalty on simple data.
3. **Why that matters (`sample_support` limit):** Resolves the sample_support overfitting trap quantitatively without hand-tuned ad-hoc complexity penalties.
4. **Simple picture:** A fortune-teller who predicts 'something will happen somewhere this year' gets far less credit when it rains on Tuesday than a forecaster who specifically predicted Tuesday rain.
5. **Disproof test:** If a flexible model with a wide prior assigned higher total probability mass than 1 across all datasets, the automatic Occam penalty would disappear.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `spread`, `budget`, `simple`, `credit`, `fit`
- **Question & purpose:** Why does probability automatically punish an overly complicated theory even when it fits the data slightly better?
- **Plain answer:** Every model has the same fixed probability budget of one to spread across all possible datasets it could explain. A complex model can explain almost anything, so it spreads its budget very thinly. A simple model puts big bets on a narrow range of outcomes. When real data lands inside that narrow range, the simple model earns more credit than a complex model with a slightly tighter fit.
- **Answer-changing condition:** Once enough data accumulates that the simple model's fit is genuinely wrong, the complex model's much stronger data match overcomes its complexity penalty.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Betting $100 on one specific horse pays far more when it wins than splitting $1 across a hundred different horses.
- **What the analogy does NOT preserve:** Racetrack odds are set by a bookmaker, whereas Bayesian evidence integrates continuously over parameter volume (the Occam factor).
- **Unfamiliar transfer puzzle:** A physicist compares a 2-parameter linear law against a 15-parameter polynomial on 12 noisy measurements. The polynomial achieves zero training error. Why does Bayesian evidence still favor the 2-parameter line?
- **Same mechanism:** The 15-parameter polynomial spreads its fixed probability budget over a vast space of wiggly curves, incurring a huge Occam factor penalty that outweighs its tiny training-error gain on 12 noisy points.

### Transfer Rubric

- **Strong:** Explains probability conservation (fixed budget of 1) and the Occam factor: the 15-parameter model spreads mass too thinly across possible datasets.
- **Partial:** Says the 15-parameter model is overfitting, without explaining why marginal likelihood automatically penalizes parameter volume.
- **Misconception:** Assumes Bayesian model selection requires adding a manual penalty term by hand because raw probability always picks the best training fit.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Marginal Likelihood / Evidence P(D|H)** | How much of a model's fixed probability budget landed on the actual observed data. |
| **Occam Factor** | The ratio of posterior to prior parameter volume measuring how tightly data constrained a complex model. |

### Evidence Boundaries

- **Boundaries:** MacKay Chapter 28 shows evidence depends on prior width and requires tractable approximations (Laplace/variational/MCMC) in high dimensions.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/ch28-occams-razor.txt (MacKay Ch 28: Model Comparison and Occam's Razor, boxes-behind-tree example, Occam factor)
