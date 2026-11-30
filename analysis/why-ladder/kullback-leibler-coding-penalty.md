# Why Using the Wrong Probability Model Costs Exact Extra Bits per Symbol

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mackay-kl-coding-penalty`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch04_source_coding_entropy.txt`
- **SHA-256:** `d1ca801337d589b518b48ab0ffec5c24b3a2328c235098ad99f969c73dd7eeac`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Relative entropy measures the exact extra bits per symbol paid when designing a code for an assumed distribution Q instead of the true distribution P.
2. **Why it helps:** Framing model mismatch as wasted coding length proves the penalty is always non-negative and zero if and only if Q matches P everywhere.
3. **Why that matters (`information` limit):** Cross-entropy loss in machine learning is literally the average message length under your model's codebook, tying statistical learning directly to compression limits.
4. **Simple picture:** Using a French Morse code table to send English text: the message still arrives intact, but every page takes extra dots and dashes because common English letters got long French codes.
5. **Disproof test:** If an assumed model Q assigns zero probability to an event that actually occurs under P, the coding penalty jumps to infinity rather than staying small.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `guess`, `truth`, `extra`, `cost`, `zero`
- **Question & purpose:** What exact price do you pay when your beliefs about how often events happen are wrong?
- **Plain answer:** When you design short labels around your guess instead of the truth, common real events accidentally get long labels. That mistake adds a strict extra cost to every message you send. The extra cost can never drop below zero, and it reaches zero only when your guess matches the truth.
- **Answer-changing condition:** If your guess claims a real event is impossible, the coding cost explodes to infinity the first time that event occurs.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Organizing a toolbelt assuming you mostly use a wrench, when the job actually requires a screwdriver on every bolt.
- **What the analogy does NOT preserve:** Toolbelt reach time is symmetric in some layouts, whereas the bit penalty of mismatch is asymmetric: missing a real event costs far more than expecting a rare event that never happens.
- **Unfamiliar transfer puzzle:** A compression app trained on English news is used to compress Python source code. Why do file sizes jump even though the compressor is still lossless?
- **Same mechanism:** The codebook was tuned to English symbol frequencies Q rather than Python frequencies P, paying the exact mismatch bit penalty.

### Transfer Rubric

- **Strong:** Identifies that mismatched frequencies give common Python tokens overly long codes, adding a non-negative extra bit penalty per symbol.
- **Partial:** Says Python looks different from English without linking to codeword length mismatch.
- **Misconception:** Thinks a mismatched lossless compressor loses data or can accidentally beat the true source floor.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Kullback-Leibler divergence D(P||Q)** | The exact average extra bits per symbol wasted by coding truth P using model Q. |
| **Cross-entropy** | Total average bits per symbol equal to the true floor plus the mismatch penalty. |

### Evidence Boundaries

- **Boundaries:** Covers discrete relative entropy and Gibbs' inequality from MacKay Ch. 4; asymmetric between P and Q.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch04_source_coding_entropy.txt: Gibbs' inequality and relative entropy
