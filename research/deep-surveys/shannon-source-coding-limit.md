# Prefix-Free Variable-Length Codes Hit the Entropy Floor at 0.6175 Bits

- **review_status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)
- **Domain:** Information Theory, Inference & Learning (MacKay)
- **Primary Source:** `raw-material/sources/ch04_source_coding_entropy.txt` (SHA-256: `d1ca801337d589b518b48ab0ffec5c24b3a2328c235098ad99f969c73dd7eeac`, `inspection_scope: selected_sections_read`)
- **Related Mechanism Brief:** `analysis/why-ladder/shannon-source-coding-limit.json`
- **Fundamental Limit:** `information`

## Why Can Shortening Frequent Messages Shrink File Size Without Losing a Single Bit—and Why Does Compression Stop at Entropy?

In Chapter 4 (*The Source Coding Theorem*) of David MacKay's *Information Theory, Inference, and Learning Algorithms*, an ensemble $X = (x, \mathcal{A}_X, \mathcal{P}_X)$ has Shannon information content $h(x) = \log_2 \frac{1}{P(x)}$ and entropy $H(X) = \sum_{x} P(x) \log_2 \frac{1}{P(x)}$.

Source coding compresses a stream of outcomes by assigning shorter binary codewords to high-probability outcomes and longer codewords to rare outcomes, subject to unique decodability (for example, prefix-free codes). Because codeword lengths $l(x)$ must satisfy Kraft's inequality $\sum_x 2^{-l(x)} \le 1$, any attempt to shorten all codewords below $H(X)$ forces distinct messages to collide under decoding.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Applies to discrete memoryless lossless compression. Lossy rate-distortion coding can transmit below $H(X)$ by accepting controlled distortion.
- **Disproof / Collapse Condition:** If all symbols in a stream are independent and uniformly distributed ($P(x) = 1/|\mathcal{A}_X|$), every symbol carries the same surprise and variable-length coding cannot beat fixed-width $\lceil \log_2 |\mathcal{A}_X| \rceil$ bits.

## 3. Hands-On Verification Experiment
In `labs/lab01_shannon_source_coding_limit.py`, we simulate a skewed 4-symbol weather-buoy source ($P = [0.90, 0.05, 0.03, 0.02]$), compute exact Shannon entropy $H(X)$, compare fixed 2-bit coding against a prefix-free Huffman code, and verify that average codeword length satisfies $H(X) \le L_{\text{avg}} < H(X) + 1$ and strictly beats fixed-width coding while remaining prefix-free.
