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
