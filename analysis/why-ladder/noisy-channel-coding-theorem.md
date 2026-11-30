# Shannon's Noisy-Channel Coding Theorem & Channel Capacity

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:noisy-channel-coding-theorem`
- **Kind:** `course_concept`
- **Source:** `raw-material/ch10-noisy-channel.txt`
- **SHA-256:** `4081603e923f96d7c009485880a8f76691a3920367958d3119b3ca473014a3b8`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Encode blocks of K message bits into long N-bit codewords spaced far apart in Hamming/signal space instead of simply repeating each bit multiple times.
2. **Why it helps:** Simple repetition forces communication rate to zero as error approaches zero, whereas block coding packs non-overlapping noise spheres up to channel capacity C = max I(X;Y) with arbitrarily tiny error.
3. **Why that matters (`information` limit):** Proves reliable communication over noisy links is limited only by the information capacity C, not by zero-rate repetition tradeoffs.
4. **Simple picture:** Repeating every word ten times slows a conversation to a crawl; choosing distinct long code phrases that sound nothing alike lets you speak fast and still recover every word through static.
5. **Disproof test:** If reliable communication with vanishing error were possible at a rate strictly greater than channel capacity C = max I(X;Y), Shannon's noisy-channel converse would be refuted.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `noise`, `block`, `bubble`, `rate`, `wall`
- **Question & purpose:** Can you send messages with almost zero mistakes over a noisy wire without slowing your speed all the way down to zero?
- **Plain answer:** Repeating every single bit cuts errors, but drags your sending rate toward zero. Instead, grouping bits into long blocks lets you space valid codewords far apart so their noise bubbles never overlap. Up to a hard speed wall called capacity, you can communicate with almost zero errors at a steady positive rate. Above that wall, noise bubbles must collide.
- **Answer-changing condition:** If you are only allowed very short messages with tiny delay, noise bubbles fluctuate more and you cannot reach full capacity cleanly.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Pilots say 'Alpha, Bravo, Charlie' instead of 'A, B, C' over static-filled radio because longer distinct words stay separated even when crackle blurs one syllable.
- **What the analogy does NOT preserve:** The phonetic alphabet uses short fixed words for human ears, whereas capacity-approaching codes pack exponentially many high-dimensional block codewords.
- **Unfamiliar transfer puzzle:** A deep-space probe has a noisy radio link with capacity 0.5 bits per pulse. An engineer tries using a 5x repetition code (rate 0.2) and still sees errors, then suggests 50x repetition. Why is long block coding strictly superior?
- **Same mechanism:** Repetition drives rate to zero to suppress errors, whereas long block codes (like LDPC) achieve near-zero error at rates approaching the full 0.5-bit capacity.

### Transfer Rubric

- **Strong:** Contrasts repetition's vanishing rate against long block codes packing disjoint noise spheres up to channel capacity C = 0.5.
- **Partial:** Says block codes are better than repetition, without naming channel capacity C or non-overlapping noise spheres.
- **Misconception:** Believes zero-error transmission over a noisy link always requires reducing rate toward zero.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Channel Capacity C = max I(X;Y)** | The exact speed wall in bits per channel use below which nearly error-free coding exists. |
| **Sphere-Packing / Typical Noise Bubbles** | Spacing long codewords apart so random channel flips stay inside non-overlapping zones. |

### Evidence Boundaries

- **Boundaries:** MacKay Chapter 10 proves existence via random block codes at large block length N; practical low-complexity decoding requires structured sparse codes (Ch 47).
- **Verification script:** `none`
- **Source spans:**
  - raw-material/ch10-noisy-channel.txt (MacKay Ch 10: Noisy-Channel Coding Theorem, random coding proof, joint typicality, capacity C)
