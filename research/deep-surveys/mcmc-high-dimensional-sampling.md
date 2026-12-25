# Guided Random Walks Sample High-Dimensional Posteriors Without Knowing Z

- **review_status:** `draft_awaiting_meaning_review` (`claims_allowed: false`)
- **Domain:** Information Theory, Inference & Learning (MacKay)
- **Primary Source:** `raw-material/sources/ch29_monte_carlo_mcmc.txt` (SHA-256: `89bbad53fcf758c68a88c564b813f6216e924cde6905b3c3cbd7495e4d108e93`, `inspection_scope: selected_sections_read`)
- **Related Mechanism Brief:** `analysis/why-ladder/mcmc-high-dimensional-sampling.json`
- **Fundamental Limit:** `boundary_constraint`

## Why Do Uniform Grids Collapse in Many Dimensions—and How Can a Random Walk Map a Distribution Without Its Total Sum?

In Chapter 29 (*Monte Carlo Methods*), MacKay explains why uniform grid evaluation fails in high-dimensional spaces: a grid with $K$ points per axis requires $K^D$ evaluations in $D$ dimensions, which explodes exponentially while almost all grid points land in negligible-density regions.

Markov chain Monte Carlo (Metropolis-Hastings) replaces exhaustive grids with a guided random walk that proposes local steps $x' \sim Q(x'; x)$ and accepts them with probability $\min\left(1, \frac{P^*(x') Q(x; x')}{P^*(x) Q(x'; x)}\right)$. Using the density ratio $P^*(x') / P^*(x)$ cancels the intractable normalizing constant $Z$, while detailed balance guarantees that long-run visit frequencies converge to the true target distribution $P(x) = P^*(x)/Z$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Mixing time can be slow in strongly correlated or multimodal distributions; local steps must be tuned to avoid tiny steps or high rejection rates.
- **Disproof / Collapse Condition:** If a target distribution has two isolated modes separated by a deep near-zero-density canyon, a local random-walk chain can remain trapped in one mode and misestimate global expectations.

## 3. Hands-On Verification Experiment
In `labs/lab04_mcmc_high_dimensional_sampling.py`, we run a deterministic seeded Metropolis-Hastings sampler on a correlated 2D Gaussian without knowing its normalizing constant $Z$, and compare its estimated mean and variance against exact analytical values versus a coarse grid.
