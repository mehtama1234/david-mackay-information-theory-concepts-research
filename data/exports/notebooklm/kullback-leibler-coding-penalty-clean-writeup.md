# Why Using the Wrong Probability Model Costs Exact Extra Bits per Symbol — Clean Companion Writeup

> **Domain:** `david-mackay-information-theory-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** What exact price do you pay when your beliefs about how often events happen are wrong?

When you design short labels around your guess instead of the truth, common real events accidentally get long labels. That mistake adds a strict extra cost to every message you send. The extra cost can never drop below zero, and it reaches zero only when your guess matches the truth. However, if your guess marks a real event impossible, the cost jumps to infinity.

## 2. 5-Rung Why-Ladder
1. **What changed:** Relative entropy measures the exact extra bits per symbol paid when designing a prefix code for an assumed distribution Q instead of the true distribution P.
2. **Why it helps:** Framing model mismatch as wasted coding length proves the penalty is always non-negative and reaches zero if and only if Q matches P everywhere.
3. **Why that matters:** Cross-entropy loss in statistical learning is literally the average message length under a model's codebook, tying model fit directly to compression limits.
4. **Simple picture:** Using a French Morse code table to send English text: the message still arrives intact, but every page takes extra dots and dashes because common English letters got long French codes.
5. **What would disprove it:** If an assumed model Q assigns zero probability to an event that actually occurs under P, the coding penalty jumps to infinity rather than staying small.

## 3. Analogy & Where It Breaks
- **Familiar example:** Organizing a toolbelt assuming you mostly use a wrench, when the job actually requires a screwdriver on every bolt.
- **Where it breaks:** Toolbelt reach time is often symmetric across swaps, whereas the bit penalty of mismatch is asymmetric: missing a real event costs far more than expecting a rare event that never happens.

## 4. Active-Recall Transfer Check
- **Scenario:** A compression app trained on English news is used to compress Python source code. Why do file sizes jump even though the compressor is still lossless?
- **Question:** *Why does average message length increase, and what happens if a Python token has zero probability under the English model?*
- **Strong answer:** Explains that mismatched frequencies give common Python tokens overly long codes, adding a non-negative extra bit penalty per symbol, and notes infinite penalty if an occurring token has zero model probability.
- **Common misconception:** Thinks a mismatched lossless compressor loses data or can beat the true source floor.
