# From One Bit of Surprise to *Intractable Sums*

`review_status: draft_awaiting_meaning_review` · `claims_allowed: false`

A plain-language guide to David MacKay's *Information Theory, Inference, and Learning Algorithms*—starting from why rare events carry more surprise than common ones, to sending messages reliably through noise, to judging competing explanations and approximating high-dimensional sums.

## Why Do Compression, Noise Correction, Model Choice, and Inference All Obey the Same Four Limits?

Every question in information theory and inference asks how much information is present, how reliably it survives noise, how much data is needed to support a complex claim, or how fast we can map an unknown distribution. Across all six verified labs in this repository, every method answers one of four physical or mathematical limits: **hard limits on bits and distinguishability** (`information`), **too few observations to pin down extra parameters** (`sample_support`), **exponentially large spaces that defeat flat grids** (`boundary_constraint`), and **slow exact sums replaced by fast optimization** (`waiting_or_movement`).

## Four Fundamental Realities That Govern Every Code and Model

Every technical term in this paper traces back to four concrete constraints:
- **1. Rare Events Carry More Surprise:** An outcome with probability $P(x)$ carries Shannon information content $h(x) = \log_2 \frac{1}{P(x)}$ bits, so common outcomes need short codes and rare outcomes need long codes.
- **2. Codewords Compete for Prefix Space:** Under unique prefix-free decoding, codeword lengths $l(x)$ must obey Kraft's inequality $\sum_x 2^{-l(x)} \le 1$, so shortening one codeword forces others to lengthen.
- **3. Probability Always Sums to One:** A flexible model that can fit many datasets must spread its total probability mass of `1` thinly across all of them, losing to a simpler model when data is scarce.
- **4. High-Dimensional Sums Grow Exponentially:** Evaluating a $D$-dimensional distribution on a $K$-point grid costs $K^D$ steps, forcing samplers and optimizers to work from unnormalized density ratios or lower bounds.

## 1. Prefix-Free Variable-Length Codes Cut Bitrate 42.5% Down to the Entropy Floor `information`

Fixed-width binary codes give every symbol the same bit length, wasting bits whenever some outcomes happen far more often than others. In Chapter 4 (*The Source Coding Theorem*), a four-symbol weather-buoy stream with probabilities $P = [0.90, 0.05, 0.03, 0.02]$ has fixed-width length `2.0` bits per symbol, even though its Shannon entropy is only $H(X) = 0.6175$ bits.

Assigning shorter binary codewords to common symbols and longer codewords to rare symbols (`lab01`) with a prefix-free Huffman code cuts average length to `1.15` bits per symbol—a **42.5%** bitrate reduction—while keeping the Kraft sum exact at `1.0`. Because Kraft's inequality forbids shrinking all codewords below $H(X)$ without causing decoding collisions, no lossless prefix-free code can beat the entropy floor.

**Disproof Test:** Make all four outcomes equally likely ($P = [0.25, 0.25, 0.25, 0.25]$): every symbol carries `2.0` bits of surprise, and variable-length coding can no longer beat fixed-width `2.0`-bit coding.

## 2. Shared Parity Block Codes Outrun Bit Repetition 1.71x Below Channel Capacity `information`

Repeating every bit three times fixes single-bit flips, yet cuts transmission rate to `0.3333` bits per channel use (`lab02`). On a Binary Symmetric Channel with flip probability $f = 0.05$, Shannon's channel capacity is $C = 1 - H_2(0.05) = 0.7136$ bits per channel use (Chapters 1, 9, and 10).

Grouping `4` data bits with `3` shared parity checks into `7`-bit codewords—the **Hamming(7,4)** block code—lifts the data rate to `0.5714` (`1.71x` higher than 3-bit repetition) while staying below $C = 0.7136$. Every single-bit flip in a 7-bit block maps back to a unique nearest codeword, yielding an analytical block error of `0.0444` (matching the simulated `0.0424` rate) compared to `0.0073` for 3-bit repetition at nearly double the throughput.

**Disproof Test:** Push the transmission rate $R$ above channel capacity $C = 0.7136$: valid codewords crowd too closely in Hamming space, preventing any block length or parity rule from driving decoding error to zero.

## 3. Marginal Evidence Picks the Simpler Model by 7.0x at Equal Peak Fit `sample_support`

Comparing models only by their best-fit score rewards extra parameters that memorize noise. In Chapter 28 (*Model Comparison and Occam's Razor*), Bayesian model comparison instead integrates the likelihood over the prior range to compute marginal evidence $P(D \mid \mathcal{H}_i) = \int P(D \mid w, \mathcal{H}_i) P(w \mid \mathcal{H}_i)\,dw$.

In `lab03`, both the simple 1-parameter model $\mathcal{H}_1$ and the flexible 2-parameter model $\mathcal{H}_2$ reach the exact same peak log-likelihood (`7.947`). Yet $\mathcal{H}_1$ achieves marginal evidence `942.525215` compared to `134.646459` for $\mathcal{H}_2$—a **7.0x** Bayes factor in favor of the simpler explanation—because $\mathcal{H}_2$ spreads its fixed prior probability budget of `1.0` over parameter regions the data never used.

**Disproof Test:** Generate data from a genuine 2-parameter pattern and collect enough samples $N$: the simpler model's best-fit likelihood drops sharply, and the richer model wins the marginal evidence integral.

## 4. Guided Random Walks Recover Correlated Posteriors Without Knowing Z `boundary_constraint`

A uniform grid with $K$ points per axis requires $K^D$ evaluations in $D$ dimensions, exploding exponentially while nearly every grid point lands in empty low-density space (Chapter 29, *Monte Carlo Methods*).

Metropolis-Hastings sampling (`lab04`) replaces exhaustive grids with a guided random walk that proposes local moves and accepts or rejects them using only the unnormalized density ratio $P^*(x') / P^*(x)$, canceling the unknown normalizing constant $Z$. Across `12,000` kept samples (`0.4792` acceptance rate) on a correlated 2D Gaussian with true covariance `0.8`, the chain recovers mean `0.0892` (true `0.0`), variance `0.9521` (true `1.0`), and covariance `0.7559` without ever computing $Z$.

**Disproof Test:** Split the target density into two isolated islands separated by a deep zero-density canyon: a local random-walk chain stays trapped in one island and misestimates global averages.

## 5. Mismatched Probability Codes Pay Exact Extra Bits—and Infinity on Zero Odds `information`

Designing a code around assumed probabilities $Q(x)$ when reality follows $P(x)$ yields expected message length $H(P, Q) = \sum_x P(x)\log_2\frac{1}{Q(x)}$ (Chapter 4, Gibbs' inequality). Subtracting true entropy $H(P)$ leaves the exact mismatch penalty $D_{\mathrm{KL}}(P \| Q) \ge 0$.

In `lab05`, a true source with entropy `1.485475` bits pays `0.0` extra bits when $Q = P$ (`q_rare = 0.2`). Shrinking $Q(\text{rare})$ to `0.1`, `0.01`, and `0.001` raises the coding penalty monotonically to `0.06406`, `0.618443`, and `1.272383` bits per symbol, while `D_KL(P||Q) = 0.322882` differs from `D_KL(Q||P) = 0.279586` by an asymmetry gap of `0.043296`. Setting $Q(\text{rare}) = 0.0$ on an event with $P(\text{rare}) = 0.2$ triggers a support failure with infinite coding penalty (`inf`).

**Disproof Test:** Assign $Q(x) = 0$ to any outcome that actually occurs ($P(x) > 0$): expected message length jumps immediately to $+\infty$ instead of staying bounded.

## 6. Variational Free Energy Bounds Log Z—and Collapses Variance Under High Correlation `waiting_or_movement`

Exact Bayesian inference requires computing $\ln Z = \ln \int P^*(z)\,dz$ over exponentially many latent states (Chapter 33, *Variational Methods*). Minimizing variational free energy $\tilde{F}(Q)$—equivalently maximizing the Evidence Lower Bound $\mathrm{ELBO}(Q) = \ln Z - D_{\mathrm{KL}}(Q \| P) \le \ln Z$—turns intractable integration into optimization.

In `lab06`, a factored mean-field Gaussian $Q(z_1)Q(z_2)$ matches $\ln Z = 1.837877$ with `0.0` gap when correlation $\rho = 0.0$. As true posterior correlation climbs through `0.3`, `0.6`, `0.9`, and `0.98`, $\mathrm{ELBO}(Q)$ stays strictly below $\ln Z$, yet the KL gap widens to `1.614463` and mean-field marginal variance collapses from `1.0` down to `0.0396` (while true marginal variance remains `1.0`).

**Disproof Test:** Sweep correlation $\rho \to 1$ under a factored family $Q(z_1)Q(z_2)$: instead of tracking the true `1.0` marginal spread, mean-field variance shrinks as $(1 - \rho^2)$ toward zero.

## How Every Information-Theory Experiment Tests Compression and Belief

| # | Pillar (Plain Name & Formal Term) | Fundamental Limit | Key Verified Lab Result |
| --- | --- | --- | --- |
| 01 | **Entropy Compression Floor** (`lab01`) | `information` | Entropy `0.6175` bits; Huffman `1.15` vs. fixed `2.0` bits (`42.5%` savings); Kraft sum `1.0` |
| 02 | **Parity Block Coding** (`lab02`) | `information` | Capacity `0.7136` at `f=0.05`; Hamming(7,4) rate `0.5714` vs. 3-rep `0.3333` (`1.71x`) |
| 03 | **Bayesian Occam's Razor** (`lab03`) | `sample_support` | Equal peak fit `7.947`; $\mathcal{H}_1$ evidence `942.53` vs. $\mathcal{H}_2$ `134.65` (`7.0x` Bayes factor) |
| 04 | **MCMC Sampling Without Z** (`lab04`) | `boundary_constraint` | `12,000` samples, `0.4792` accept; est cov `0.7559` vs. true `0.8`, var `0.9521` |
| 05 | **KL Mismatch Coding Penalty** (`lab05`) | `information` | Entropy `1.485475` bits; asymmetry `0.043296`; `q_rare=0.0` triggers `inf` support failure |
| 06 | **Variational Free Energy Bound** (`lab06`) | `waiting_or_movement` | Gap `0.0` at $\rho=0$; at $\rho=0.98$, KL gap `1.614463` and mean-field var drops to `0.0396` |
