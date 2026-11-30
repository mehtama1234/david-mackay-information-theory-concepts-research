# Symbol Codes, Kraft's Inequality & Huffman Optimal Trees

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:kraft-inequality-huffman-codes`
- **Kind:** `course_concept`
- **Source:** `raw-material/ch05-symbol-codes.txt`
- **SHA-256:** `29e317025b2cc845e8d3fc2ac1d5b40243b6f85480b44ccfe602ac35715452ba`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Assign variable-length prefix-free binary codewords obeying Kraft's budget sum(2^-l_i) <= 1 via Huffman's bottom-up merging of the two least-probable symbols.
2. **Why it helps:** Prefix-free codes decode instantaneously without separators, Kraft's inequality prices every short codeword by the tree budget it consumes, and Huffman matches lengths to log2(1/p_i) within 1 bit of entropy.
3. **Why that matters (`information` limit):** Tightens the information encoding budget to H(X) <= L < H(X) + 1 bit per symbol while showing why stream/arithmetic codes beat integer-bit symbol codes.
4. **Simple picture:** Every short branch you claim on a binary decision tree blocks off an entire subtree below it, so you spend short branches only on the most frequent messages.
5. **Disproof test:** If a uniquely decodable binary code had lengths satisfying sum(2^-l_i) > 1, Kraft's inequality would be violated.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `short`, `tree`, `budget`, `start`, `rarity`
- **Question & purpose:** How do you assign shorter codes to common letters without the receiver ever getting confused where one letter ends and the next begins?
- **Plain answer:** If no code is the start of another code, the receiver knows instantly when each symbol ends. Every short code spends a large slice of your fixed tree budget, leaving fewer branches for other symbols. Merging the two rarest symbols first builds the cheapest tree, matching code length closely to symbol rarity.
- **Answer-changing condition:** When one symbol happens 99% of the time, giving it a whole 1-bit symbol code wastes almost a full bit per symbol; stream coding fixes that integer rounding.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Area codes and emergency numbers like 911 never appear as the start of any normal seven-digit phone number so the switchboard connects immediately.
- **What the analogy does NOT preserve:** Phone numbers are chosen for human memory and geography, whereas Huffman trees dynamically minimize expected bit length from exact symbol probabilities.
- **Unfamiliar transfer puzzle:** A telemetry link sends status 'OK' 95% of the time and 'ERR' 5% of the time. Why does a single-symbol Huffman code still cost 1 full bit per message even though entropy is only 0.29 bits?
- **Same mechanism:** Symbol codes must spend at least 1 whole integer bit per symbol; reaching the 0.29-bit entropy floor requires blocking multiple symbols or using a stream/arithmetic code.

### Transfer Rubric

- **Strong:** Explains the 1-bit integer-length floor of single-symbol prefix codes (H <= L < H+1) and recommends block or arithmetic/stream coding.
- **Partial:** Notes that 'OK' still takes 1 bit, without connecting it to the integer-length overhead or stream coding.
- **Misconception:** Assumes Huffman coding always equals exact entropy H(X) on every source.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Kraft Inequality** | The fixed tree budget sum(2^-l_i) <= 1 governing how many short prefix-free codes can coexist. |
| **Huffman Coding** | Building the shortest prefix-free tree by repeatedly merging the two rarest symbols. |

### Evidence Boundaries

- **Boundaries:** MacKay Chapter 5 proves Huffman optimality among symbol codes and notes its up-to-1-bit integer rounding penalty when probabilities are skewed.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/ch05-symbol-codes.txt (MacKay Ch 5: Symbol codes, supermarket/Kraft budget, Gibbs inequality, Huffman optimality)
