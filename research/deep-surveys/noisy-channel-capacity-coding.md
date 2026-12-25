# Shared Parity Block Codes Outrun Bit Repetition Below Channel Capacity

- **review_status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)
- **Domain:** Information Theory, Inference & Learning (MacKay)
- **Primary Sources:**
  - `raw-material/sources/ch09_10_noisy_channel.txt` (SHA-256: `2f8dd3e728aa71682b54c6a3a5623eb6e8169d3d59e01c910eec1f328333daf1`, `inspection_scope: selected_sections_read`)
  - `raw-material/sources/ch01_intro_coding.txt` (SHA-256 verified local file)
- **Related Mechanism Brief:** `analysis/why-ladder/noisy-channel-capacity-coding.json`
- **Fundamental Limit:** `information`

## Why Do Shared Parity Blocks Fix Noise Without Driving Data Speed to Zero?

MacKay Chapters 1, 9, and 10 contrast naive bit repetition against block error-correcting codes and Shannon's Noisy-Channel Coding Theorem. Repeating each bit $R$ times reduces error probability only by driving the transmission rate $1/R$ toward zero.

Block codes instead group $K$ data bits with shared parity checks into $N$-bit codewords. In $N$-dimensional binary space, valid codewords are separated by a minimum Hamming distance so that noisy received vectors snap back to the unique nearest valid codeword. For a Binary Symmetric Channel with flip probability $f$, the channel capacity is $C = 1 - H_2(f)$ bits per channel use, and reliable communication is achievable at any rate $R < C$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Holds for discrete memoryless channels with unbounded block length $N$ and decoding latency. Real channels with bursty fading or strict delay budgets incur finite-blocklength penalties.
- **Disproof / Collapse Condition:** Attempting to transmit at any rate $R > C$ makes valid codewords crowd too closely in Hamming space, preventing any block length or parity scheme from driving decoding error to zero.

## 3. Hands-On Verification Experiment
In `labs/lab02_noisy_channel_capacity_coding.py`, we simulate a Binary Symmetric Channel ($f = 0.05$) comparing 3-times repetition (rate $1/3$) against the Hamming(7,4) block code (rate $4/7$), measuring block error rates across all single-bit flip patterns and verifying $R_{\text{Hamming}} > R_{\text{rep}}$ while remaining below $C = 1 - H_2(0.05)$.
