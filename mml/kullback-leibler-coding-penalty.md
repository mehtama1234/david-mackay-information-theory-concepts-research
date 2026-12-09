# Why Using the Wrong Probability Model Costs Exact Extra Bits per Symbol

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** guess, truth, extra, cost, zero

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** What exact price do you pay when your beliefs about how often events happen are wrong?

When you design short labels around your guess instead of the truth, common real events accidentally get long labels. That mistake adds a strict extra cost to every message you send. The extra cost can never drop below zero, and it reaches zero only when your guess matches the truth. However, if your guess marks a real event impossible, the cost jumps to infinity.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Relative entropy measures the exact extra bits per symbol paid when designing a prefix code for an assumed distribution Q instead of the true distribution P.
2. **Why it helps:** Framing model mismatch as wasted coding length proves the penalty is always non-negative and reaches zero if and only if Q matches P everywhere.
3. **Why that matters:** Cross-entropy loss in statistical learning is literally the average message length under a model's codebook, tying model fit directly to compression limits.
4. **Simple picture:** Using a French Morse code table to send English text: the message still arrives intact, but every page takes extra dots and dashes because common English letters got long French codes.
5. **What would disprove it:** If an assumed model Q assigns zero probability to an event that actually occurs under P, the coding penalty jumps to infinity rather than staying small.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Organizing a toolbelt assuming you mostly use a wrench, when the job actually requires a screwdriver on every bolt.
- **Where the analogy breaks:** Toolbelt reach time is often symmetric across swaps, whereas the bit penalty of mismatch is asymmetric: missing a real event costs far more than expecting a rare event that never happens.
- **Boundary / counterexample:** Covers discrete relative entropy and Gibbs' inequality from MacKay Ch. 4; asymmetric between P and Q and infinite if Q assigns zero where P is positive.
- **Transfer puzzle:** A compression app trained on English news is used to compress Python source code. Why do file sizes jump even though the compressor is still lossless? *Why does average message length increase, and what happens if a Python token has zero probability under the English model?*
  - *Strong answer:* Explains that mismatched frequencies give common Python tokens overly long codes, adding a non-negative extra bit penalty per symbol, and notes infinite penalty if an occurring token has zero model probability.
  - *Common misconception:* Thinks a mismatched lossless compressor loses data or can beat the true source floor.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Kullback-Leibler divergence D(P||Q)** (The exact average extra bits per symbol wasted by coding truth P using model Q.), **Cross-entropy** (Total average bits per symbol equal to the true floor plus the mismatch penalty.)
- **Source:** `research/deep-surveys/kullback-leibler-coding-penalty.md` (SHA-256: `80368d41c0c16aa5…`)
- **What proof does not establish:** Covers discrete relative entropy and Gibbs' inequality from MacKay Ch. 4; D(P||Q) is not a symmetric distance metric.
