# Variational Free Energy Turns Intractable Sums Into a Tight Lower Bound

- **review_status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)
- **Domain:** Information Theory, Inference & Learning (MacKay)
- **Primary Source:** `raw-material/sources/ch33_variational_free_energy.txt` (SHA-256: `1192bdf642d37aa95aea3af2ada81a2945aa842bf842b753bb7bc22fc2c5d4ca`, `inspection_scope: selected_sections_read`)
- **Related Mechanism Brief:** `analysis/why-ladder/variational-free-energy-bound.json`
- **Fundamental Limit:** `waiting_or_movement`

## Why Can Optimization Replace Exponential Integration—and Why Do Factored Approximations Shrink Variance?

In Chapter 33 (*Variational Methods*) of David MacKay's *Information Theory, Inference, and Learning Algorithms*, exact Bayesian inference requires computing the normalizing evidence $Z = \int P^*(z)\,dz$, which involves summing or integrating over exponentially many latent configurations. Variational inference introduces a tractable approximating family $Q(z)$ and minimizes the variational free energy $\tilde{F}(Q) = \mathbb{E}_Q[\ln Q(z) - \ln P^*(z)]$.

Because $\tilde{F}(Q) = D_{\mathrm{KL}}(Q \| P) - \ln Z$ and $D_{\mathrm{KL}}(Q \| P) \ge 0$, minimizing $\tilde{F}(Q)$ (equivalently maximizing the Evidence Lower Bound $\mathrm{ELBO}(Q) = -\tilde{F}(Q) \le \ln Z$) simultaneously drives $Q$ toward the true posterior $P$ and tightens a guaranteed lower bound on $\ln Z$. This converts intractable high-dimensional integration into deterministic optimization.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** The bound's tightness is limited by the expressiveness of $Q$; in a factored mean-field family $Q(z) = \prod_i Q_i(z_i)$, correlations between variables cannot be represented.
- **Disproof / Collapse Condition:** As true posterior correlation $\rho \to 1$, the optimal mean-field approximation leaves an irreducible KL gap and systematically underestimates marginal variance ($\sigma_{q,i}^2 = (1 - \rho^2)\sigma_{p,i}^2 \to 0$).

## 3. Hands-On Verification Experiment
In `labs/lab06_variational_free_energy_bound.py`, we run closed-form coordinate ascent for a 2D mean-field Gaussian $Q(z_1)Q(z_2)$ approximating a correlated Gaussian posterior $P(z_1, z_2)$ and sweep $\rho \in \{0.0, 0.3, 0.6, 0.9, 0.98\}$, verifying $\mathrm{ELBO}(Q) \le \ln Z$ everywhere and measuring the exact KL gap and variance-collapse crossover as $\rho$ increases.
