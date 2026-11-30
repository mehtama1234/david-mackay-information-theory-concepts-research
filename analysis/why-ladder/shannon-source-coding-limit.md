# Why Average Surprise Sets the Unbreakable Floor on Lossless Compression

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mackay-shannon-source-coding`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch04_source_coding_entropy.txt`
- **SHA-256:** `d1ca801337d589b518b48ab0ffec5c24b3a2328c235098ad99f969c73dd7eeac`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Source coding assigns shorter binary codewords to frequent outcomes and longer codewords to rare outcomes according to log2(1/p).
2. **Why it helps:** Matching codeword length to outcome probability removes wasted bits from predictable symbols while keeping every message uniquely decodable.
3. **Why that matters (`information` limit):** No lossless code can compress a stream below its true Shannon information content without making two distinct messages collide.
4. **Simple picture:** Morse code gives the common letter E a single dot and the rare letter Q four marks, so telegrams stay short without losing a single letter.
5. **Disproof test:** If every symbol in a stream is equally likely and independent, variable-length coding cannot beat fixed-width binary labels.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `common`, `rare`, `short`, `label`, `clash`
- **Question & purpose:** How short can you pack a message without losing a single detail?
- **Plain answer:** Give common outcomes a short label and rare outcomes a longer label. That saves space on average without causing two messages to clash. Even the cleverest labeling hits a hard floor set by how surprising the stream truly is. Pushing below that floor forces distinct messages to share one label.
- **Answer-changing condition:** If all outcomes are equally likely, every label must have the same length and no compression is possible.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Packing a suitcase by putting everyday shirts on top in small rolls while keeping heavy winter boots in a larger corner.
- **What the analogy does NOT preserve:** Physical suitcases have fixed volume regardless of how often you wear each shirt, whereas coding saves bits specifically across repeated transmissions.
- **Unfamiliar transfer puzzle:** A weather buoy transmits 'calm' 90% of the time and three rare storm alerts 10% of the time. Why does a fixed 2-bit code waste battery compared to a variable-length code?
- **Same mechanism:** Assigning a 1-bit label to 'calm' exploits skewed probability while remaining lossless.

### Transfer Rubric

- **Strong:** Assigns 1 bit to 'calm' and longer prefix-free codes to storm alerts, cutting average bits per transmission close to the source information floor.
- **Partial:** Notes 'calm' should get a shorter code but forgets prefix-free decodability.
- **Misconception:** Believes any file can always be compressed further by running a compressor twice.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Shannon entropy H(X)** | The average surprise per symbol, setting the minimum average bits needed for lossless coding. |
| **Prefix-free (Huffman) code** | A variable-length codebook where no valid label is the start of another label, preventing clashes. |

### Evidence Boundaries

- **Boundaries:** Covers discrete memoryless lossless compression from MacKay Ch. 4; lossy rate-distortion allows lower bitrates by accepting distortion.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch04_source_coding_entropy.txt: Chapter 4 The Source Coding Theorem
