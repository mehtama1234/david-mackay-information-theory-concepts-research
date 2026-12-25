---

<!-- Slide 1 -->

Core Thesis · Slide 01

# One Set of Information and Probability Limits Governs Compression, Noise, Model Choice, and Inference

`review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

Six verified labs from David MacKay's *Information Theory, Inference, and Learning Algorithms* show how entropy, channel capacity, marginal evidence, random walks, coding penalties, and variational bounds all trace back to four hard limits.

## Why Do Compression, Noise Correction, Model Choice, and Inference All Share One Math?
- **Entropy Floor (`lab01`):** Prefix-free Huffman coding cuts average message length by **42.5%** (`2.0` → `1.15` bits) toward the `0.6175`-bit Shannon entropy floor.
- **Noisy Channel Capacity (`lab02`):** Hamming(7,4) block codes reach **0.5714** bits/use (**1.71x** faster than 3-bit repetition) below capacity `0.7136`.
- **Automatic Simplicity (`lab03`):** Marginal evidence prefers the simpler 1-parameter model by **7.0x** even at identical peak fit (`7.947`).
- **Tractable High-Dimensional Inference (`lab04`–`lab06`):** Guided random walks and lower-bound optimization bypass exponential sums while exposing support and variance-collapse limits.

---

<!-- Slide 2 -->

Four Limits · Slide 02

## Four Fundamental Realities Govern Every Lab

Every concept in this repository answers one of four physical or mathematical constraints.

### The Four Constraints
- **1. `information` (`lab01`, `lab02`, `lab05`):** Symbol probabilities set an exact bit floor (`0.6175` bits), channel noise sets a speed ceiling (`0.7136` bits/use), and wrong odds pay exact extra bits (`D_KL`).
- **2. `sample_support` (`lab03`):** Total prior probability sums to `1.0`, so unused parameter volume penalizes over-flexible models when samples are limited.
- **3. `boundary_constraint` (`lab04`):** A $K^D$ grid explodes with dimension $D$, forcing samplers to walk locally using unnormalized density ratios.
- **4. `waiting_or_movement` (`lab06`):** Exact normalizing integrals take exponential time, so variational optimization trades a tight lower bound against factored variance collapse.

---

<!-- Slide 3 -->

Mechanism 01 · Source Coding · Slide 03

## Prefix-Free Variable-Length Codes Hit the Entropy Floor at 0.6175 Bits

Why shortening frequent messages shrinks file size by 42.5% without losing a single bit—and why compression stops at Shannon entropy.

### Exact Mechanism (`lab01`)
- A 4-symbol weather-buoy source ($P = [0.90, 0.05, 0.03, 0.02]$) has fixed-width cost **2.0 bits/symbol** and Shannon entropy **0.6175 bits**.
- Prefix-free Huffman coding assigns short codewords to common symbols and long codewords to rare ones, cutting average length to **1.15 bits** (**42.5%** savings) with Kraft sum **1.0**.

### Disproof Test
Make all four symbols equally likely ($P = [0.25, 0.25, 0.25, 0.25]$): every symbol carries `2.0` bits of surprise, so variable-length coding cannot beat fixed-width `2.0`-bit coding.

---

<!-- Slide 4 -->

Mechanism 02 · Noisy Channels · Slide 04

## Shared Parity Block Codes Outrun Bit Repetition 1.71x Below Channel Capacity

Why shared parity checks fix bit flips without driving transmission speed toward zero.

### Exact Mechanism (`lab02`)
- On a Binary Symmetric Channel ($f = 0.05$), Shannon capacity is **0.7136** bits per channel use.
- Repeating each bit 3 times cuts rate to **0.3333** (`0.0073` block error).
- Grouping 4 data bits with 3 shared parity bits—**Hamming(7,4)**—lifts rate to **0.5714** (**1.71x** faster) while correcting every 1-bit flip (`0.0444` analytical / `0.0424` simulated block error).

### Disproof Test
Transmit at any rate $R > 0.7136$: valid codewords crowd too closely in Hamming space, preventing any block code from driving decoding error to zero.

---

<!-- Slide 5 -->

Mechanism 03 · Model Comparison · Slide 05

## Marginal Evidence Picks the Simpler Model by 7.0x at Equal Peak Fit

Why a simpler explanation wins even when a flexible model matches the data just as well.

### Exact Mechanism (`lab03`)
- Both 1-parameter ($\mathcal{H}_1$) and 2-parameter ($\mathcal{H}_2$) models reach identical peak log-likelihood (**7.947**).
- Integrating over prior parameter ranges gives $\mathcal{H}_1$ marginal evidence **942.53** vs. $\mathcal{H}_2$ **134.65**—a **7.0x** Bayes factor—because $\mathcal{H}_2$ spreads its fixed prior budget of `1.0` over unused complexity.

### Disproof Test
Generate data from a true 2-parameter pattern and collect enough samples: $\mathcal{H}_1$'s peak fit collapses and $\mathcal{H}_2$ wins the evidence integral.

---

<!-- Slide 6 -->

Mechanism 04 · High-Dimensional Sampling · Slide 06

## Guided Random Walks Sample High-Dimensional Posteriors Without Knowing Z

Why uniform grids collapse in many dimensions—and how local density ratios recover correlated distributions.

### Exact Mechanism (`lab04`)
- A $K$-point-per-axis grid costs $K^D$ evaluations and wastes almost all points in empty space.
- Metropolis-Hastings uses only the unnormalized ratio $P^*(x') / P^*(x)$, canceling the unknown normalizing constant $Z$.
- Over **12,000** kept samples (**0.4792** acceptance), the chain recovers mean **0.0892** (true `0.0`), variance **0.9521** (true `1.0`), and covariance **0.7559** (true `0.8`).

### Disproof Test
Separate two density islands by a deep zero-density canyon: a local random walk stays trapped in one island and misestimates global averages.

---

<!-- Slide 7 -->

Mechanism 05 · Coding Penalty · Slide 07

## Mismatched Probability Codes Pay Exact Extra Bits—and Infinity on Zero Odds

Why guessing the wrong event odds always costs extra bits, and blows up when a real event gets zero odds.

### Exact Mechanism (`lab05`)
- True source entropy is **1.485475** bits; an exact match ($Q = P$, `q_rare = 0.2`) pays **0.0** extra bits.
- Shrinking `q_rare` to `0.1`, `0.01`, and `0.001` raises the mismatch penalty to **0.06406**, **0.618443**, and **1.272383** bits/symbol (`D_KL(P||Q) = 0.322882` vs. `D_KL(Q||P) = 0.279586`, asymmetry **0.043296**).
- Setting `q_rare = 0.0` when `P(rare) = 0.2` triggers a support failure with **infinite (`inf`)** coding penalty.

### Disproof Test
Assign $Q(x) = 0$ to any event with $P(x) > 0$: expected codeword length jumps immediately to $+\infty$.

---

<!-- Slide 8 -->

Mechanism 06 · Variational Inference · Slide 08

## Variational Free Energy Bounds Log Z—and Collapses Variance Under High Correlation

Why optimization can replace exponential integration—and why factored approximations shrink variance.

### Exact Mechanism (`lab06`)
- Minimizing variational free energy maximizes $\mathrm{ELBO}(Q) = \ln Z - D(Q \| P) \le \ln Z$, turning intractable integration into optimization.
- At zero correlation ($\rho = 0.0$), mean-field $Q(z_1)Q(z_2)$ hits **0.0** mismatch gap (`ELBO = log Z = 1.837877`).
- At $\rho = 0.98$, $\mathrm{ELBO}$ (`-1.391049`) stays strictly below $\ln Z$ (`0.223414`), but the mismatch gap grows to **1.614463** and mean-field variance collapses from `1.0` to **0.0396**.

### Disproof Test
Increase correlation $\rho \to 1$ under a factored family $Q(z_1)Q(z_2)$: marginal variance shrinks as $(1 - \rho^2)$ toward zero instead of matching the true `1.0` spread.
