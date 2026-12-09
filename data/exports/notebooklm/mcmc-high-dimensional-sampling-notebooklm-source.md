# david-mackay-information-theory-concepts-research — Why Guided Random Walks Beat Grid Search in High Dimensions

# Deep Survey: MCMC High-Dimensional Sampling (`mcmc-high-dimensional-sampling`)

- **Domain:** `david-mackay-information-theory-concepts-research`
- **Primary Source:** `raw-material/sources/ch29_monte_carlo_mcmc.txt` (SHA-256: `89bbad53fcf758c68a88c564b813f6216e924cde6905b3c3cbd7495e4d108e93`, `inspection_scope: selected_sections_read`)
- **Promoted Why-Ladder:** `analysis/why-ladder/mcmc-high-dimensional-sampling.json`
- **Fundamental Limit:** `boundary_constraint`

## 1. Core Mechanism & First-Principles Structure
In Chapter 29 (*Monte Carlo Methods*), MacKay explains why uniform grid evaluation fails in high-dimensional spaces: a grid with $K$ points per axis requires $K^D$ evaluations in $D$ dimensions, which explodes exponentially while almost all grid points land in negligible-density regions.

Markov chain Monte Carlo (Metropolis-Hastings) replaces exhaustive grids with a guided random walk that proposes local steps $x' \sim Q(x'; x)$ and accepts them with probability $\min\left(1, \frac{P^*(x') Q(x; x')}{P^*(x) Q(x'; x)}\right)$. Using the density ratio $P^*(x') / P^*(x)$ cancels the intractable normalizing constant $Z$, while detailed balance guarantees that long-run visit frequencies converge to the true target distribution $P(x) = P^*(x)/Z$.

## 2. Boundary Conditions & Disproof Test
- **Boundary:** Mixing time can be slow in strongly correlated or multimodal distributions; local steps must be tuned to avoid tiny steps or high rejection rates.
- **Disproof / Collapse Condition:** If a target distribution has two isolated modes separated by a deep near-zero-density canyon, a local random-walk chain can remain trapped in one mode and misestimate global expectations.

## 3. Verification Plan (Zero-GPU Lab)
In `labs/lab04_mcmc_high_dimensional_sampling.py`, we run a deterministic seeded Metropolis-Hastings sampler on a correlated 2D Gaussian without knowing its normalizing constant $Z$, and compare its estimated mean and variance against exact analytical values versus a coarse grid.

---

# Why Guided Random Walks Beat Grid Search in High Dimensions

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** grid, walk, hill, visit, ratio

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How do you measure the average height of a hidden mountain range without visiting every square mile?

Checking every point on a fine grid explodes in size as soon as you add more directions. Instead, take a guided walk that compares the height ratio of a proposed step to your current spot. Always step uphill, and sometimes step downhill. Over time, your visits match the shape of the hill. If two distant hills are separated by a deep flat valley, a short-step walk may never cross and will miss the second hill.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Markov chain Monte Carlo proposes local moves and accepts or rejects them using the unnormalized density ratio, focusing samples on the typical set.
2. **Why it helps:** Evaluating ratios cancels the intractable normalizing constant and concentrates visits where probability mass actually lives instead of wasting evaluations on empty grid corners.
3. **Why that matters:** The number of grid points grows exponentially with dimension, making exhaustive grid integration physically impossible beyond a handful of variables.
4. **Simple picture:** Mapping the elevation of a mountain range by sending a hiker who prefers uphill steps and occasionally steps downhill, instead of measuring every square meter of an empty desert.
5. **What would disprove it:** If the target landscape has two high peaks separated by a deep zero-density canyon, a local random walk can get trapped on one peak and misestimate global averages.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Surveying where shoppers spend time in a mall by following a shopper's path rather than placing a counter on every floor tile.
- **Where the analogy breaks:** A real shopper has changing personal goals, whereas the sampler follows a strict acceptance rule designed so long-run visit frequencies match the exact target density.
- **Boundary / counterexample:** Covers Metropolis sampling principles from MacKay Ch. 29; mixing time can still be slow in multimodal or tightly correlated spaces.
- **Transfer puzzle:** A physicist needs the average energy of 500 interacting magnets, which has 2^500 states. Why does flipping one spin at a time using energy ratios work when enumerating all states cannot? *Why does local ratio sampling succeed on 500 spins where enumeration fails, and what landscape feature can still trap it?*
  - *Strong answer:* Explains that state count grows exponentially, while ratio-based local proposals cancel the normalizing sum and concentrate samples in high-probability regions.
  - *Common misconception:* Thinks only accepting uphill moves gives the right average.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Metropolis-Hastings algorithm** (A guided random walk that accepts or rejects proposed steps using the target density ratio.), **Detailed balance** (The symmetry condition guaranteeing that long-run visit frequencies equal the true target distribution.)
- **Source:** `research/deep-surveys/mcmc-high-dimensional-sampling.md` (SHA-256: `4317f9b648b08352…`)
- **What proof does not establish:** Covers Metropolis sampling principles from MacKay Ch. 29; mixing time can still be slow in multimodal or tightly correlated spaces.
