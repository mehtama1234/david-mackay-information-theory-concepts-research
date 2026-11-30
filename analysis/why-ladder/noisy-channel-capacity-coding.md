# Why Smart Block Codes Beat Simple Repetition on a Noisy Wire

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mackay-noisy-channel-capacity`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch09_10_noisy_channel.txt`
- **SHA-256:** `2f8dd3e728aa71682b54c6a3a5623eb6e8169d3d59e01c910eec1f328333daf1`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Block error-correcting codes spread parity checks across many bits at once instead of repeating each single bit multiple times.
2. **Why it helps:** Packing valid codewords far apart in high-dimensional space lets a receiver snap noisy strings back to the unique nearest valid word while keeping a non-zero data rate.
3. **Why that matters (`information` limit):** Simple repetition drives the useful transmission rate to zero as you demand lower error, whereas block coding approaches Shannon's non-zero channel capacity.
4. **Simple picture:** Instead of shouting every letter five times in a noisy room, choosing only full words that sound completely different from each other so one misheard letter is still unmistakable.
5. **Disproof test:** If you try to transmit faster than channel capacity C, no block length or parity scheme can drive the decoding error probability to zero.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `noise`, `check`, `group`, `gap`, `speed`
- **Question & purpose:** Can you send reliable messages over a noisy line without slowing to a crawl?
- **Plain answer:** Repeating every single bit over and over fights noise only by ruining your speed. Grouping bits together and adding shared check bits keeps valid messages separated by a wide gap. When noise flips a few bits, the receiver still sees which message is closest while keeping good speed.
- **Answer-changing condition:** If you push speed above the wire's hard noise limit, valid messages crowd too close and errors become unavoidable.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Using the phonetic alphabet ('Alpha', 'Bravo', 'Charlie') over static-filled radio so one garbled syllable never confuses two letters.
- **What the analogy does NOT preserve:** The phonetic alphabet uses short fixed words, whereas capacity-approaching codes rely on very long blocks where random noise averages out tightly.
- **Unfamiliar transfer puzzle:** A deep-space probe faces random bit flips on 5% of transmissions. Why does a 7-bit parity block outperform sending every bit 3 times?
- **Same mechanism:** Shared parity checks across a block achieve higher information rate per bit for the same error protection.

### Transfer Rubric

- **Strong:** Explains that shared parity checks separate valid codewords at a higher data rate (4/7 vs 1/3) while still correcting single-bit flips.
- **Partial:** Notes that repetition wastes bandwidth without explaining codeword separation.
- **Misconception:** Thinks zero-error communication over a noisy channel requires slowing the rate all the way to zero.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Channel capacity C** | The maximum reliable information rate per channel use permitted by the noise level. |
| **Hamming(7,4) code** | A block code adding 3 shared parity checks to 4 data bits so any single-bit flip is uniquely corrected. |

### Evidence Boundaries

- **Boundaries:** Covers discrete memoryless channels from MacKay Ch. 1 and 9–10; real wireless channels also contend with bursty fading and delay budgets.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch01_intro_coding.txt: Repetition vs Hamming(7,4)
  - raw-material/sources/ch09_10_noisy_channel.txt: Noisy-Channel Coding Theorem
