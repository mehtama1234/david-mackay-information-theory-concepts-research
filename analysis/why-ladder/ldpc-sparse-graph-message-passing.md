# Low-Density Parity-Check (LDPC) Codes & Sparse Message Passing

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:ldpc-sparse-graph-message-passing`
- **Kind:** `course_concept`
- **Source:** `raw-material/ch47-ldpc-codes.txt`
- **SHA-256:** `c77a1ad2b933dcda3e8adf1ae343cd6d1b767190e013867919329a6b1d5e6781`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Construct error-correcting codes from sparse bipartite parity-check graphs (few 1s per row/column) decoded iteratively by local belief-propagation (sum-product) message passing.
2. **Why it helps:** Sparsity keeps per-iteration decoding cost linear in block length O(N) while long random-like sparse graphs behave locally like trees, approaching Shannon's capacity limit within fractions of a decibel.
3. **Why that matters (`waiting_or_movement` limit):** Solves both the information capacity limit and the waiting_or_movement decoding-complexity wall that made dense random block codes unusable.
4. **Simple picture:** Solving a giant Sudoku puzzle where each clue only links a few squares lets neighbors pass quick local hints until every corrupted digit snaps back into place.
5. **Disproof test:** If dense random parity-check matrices could be decoded at the same linear O(N) time and near-capacity error rate as sparse LDPC graphs, sparsity would not be driving decoding tractability.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `sparse`, `check`, `hint`, `pass`, `fast`
- **Question & purpose:** How can a receiver decode giant capacity-approaching error codes in real time without checking exponentially many possible messages?
- **Plain answer:** Dense random codes reach top speed limits, but finding the original message requires an impossibly slow global search. Making each parity check touch only a tiny sparse handful of bits turns the code into a loose network of local clues. Neighbors pass quick probability hints back and forth until errors clear out fast.
- **Answer-changing condition:** If the sparse network has many tiny short loops, hints echo back to themselves and iterative decoding can stall.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Solving a crossword puzzle by passing clues between intersecting horizontal and vertical words fixes typos far faster than testing every possible combination of letters on the grid.
- **What the analogy does NOT preserve:** Crossword words are discrete dictionary lookups, whereas LDPC decoding passes continuous log-likelihood ratio beliefs over noisy real-valued signals.
- **Unfamiliar transfer puzzle:** A 5G modem team needs near-Shannon-capacity decoding on 10,000-bit frames within microseconds. Why does a sparse parity-check graph with belief propagation beat a dense maximum-likelihood lookup?
- **Same mechanism:** Dense maximum-likelihood decoding scales exponentially in block length, whereas sparse LDPC message passing runs in O(N) parallel local updates per round while approaching channel capacity.

### Transfer Rubric

- **Strong:** Contrasts exponential dense decoding against linear O(N) sparse message passing and notes the short-cycle/girth condition for reliable convergence.
- **Partial:** Says LDPC is faster and near capacity, without explaining how sparsity enables local message passing.
- **Misconception:** Assumes sparser codes automatically have weaker error correction than dense codes of the same length.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Low-Density Parity-Check (LDPC) Code** | A block error code whose check matrix is almost all zeros so each check links only a few bits. |
| **Sum-Product / Belief Propagation Decoding** | Passing local probability hints back and forth across a sparse check graph until noise clears. |

### Evidence Boundaries

- **Boundaries:** MacKay Chapter 47 notes loopy belief propagation is approximate on graphs with cycles and can exhibit error floors on poorly constructed short-cycle graphs.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/ch47-ldpc-codes.txt (MacKay Ch 47: Gallager/MacKay LDPC codes, sparse factor graph, sum-product decoding, Shannon-limit performance)
