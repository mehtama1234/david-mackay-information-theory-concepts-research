# Why Guided Random Walks Beat Grid Search in High Dimensions

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mackay-mcmc-sampling`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch29_monte_carlo_mcmc.txt`
- **SHA-256:** `89bbad53fcf758c68a88c564b813f6216e924cde6905b3c3cbd7495e4d108e93`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Markov chain Monte Carlo proposes local moves and accepts or rejects them using the unnormalized density ratio, focusing samples on the typical set.
2. **Why it helps:** Evaluating ratios cancels the intractable normalizing constant and concentrates visits where probability mass actually lives instead of wasting evaluations on empty grid corners.
3. **Why that matters (`boundary_constraint` limit):** The number of grid points grows exponentially with dimension, making exhaustive grid integration physically impossible beyond a handful of variables.
4. **Simple picture:** Mapping the elevation of a mountain range by sending a hiker who prefers uphill steps and occasionally steps downhill, instead of measuring every square meter of an empty desert.
5. **Disproof test:** If the target landscape has two high peaks separated by a deep zero-density canyon, a local random walk can get trapped on one peak and misestimate global averages.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `grid`, `walk`, `hill`, `visit`, `ratio`
- **Question & purpose:** How do you measure the average height of a hidden mountain range without visiting every square mile?
- **Plain answer:** Checking every point on a fine grid explodes in size as soon as you add more directions. Instead, take a guided walk that compares the height ratio of a proposed step to your current spot. Always step uphill, and sometimes step downhill. Over time, your visits match the shape of the hill.
- **Answer-changing condition:** If two distant hills are separated by a deep flat valley, a short-step walk may never cross and will miss the second hill.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Surveying where shoppers spend time in a mall by following a shopper's path rather than placing a counter on every floor tile.
- **What the analogy does NOT preserve:** A real shopper has changing personal goals, whereas the sampler follows a strict acceptance rule designed so long-run visit frequencies match the exact target density.
- **Unfamiliar transfer puzzle:** A physicist needs the average energy of 500 interacting magnets, which has 2^500 states. Why does flipping one spin at a time using energy ratios work when enumerating all states cannot?
- **Same mechanism:** Local ratio-based transitions sample the high-probability typical set without computing the impossible sum over all 2^500 states.

### Transfer Rubric

- **Strong:** Explains that state count grows exponentially, while ratio-based local proposals cancel the normalizing sum and concentrate samples in high-probability regions.
- **Partial:** Says sampling is faster than enumeration without explaining why ratios avoid the normalizing constant.
- **Misconception:** Thinks only accepting uphill moves gives the right average.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Metropolis-Hastings algorithm** | A guided random walk that accepts or rejects proposed steps using the target density ratio. |
| **Detailed balance** | The symmetry condition guaranteeing that long-run visit frequencies equal the true target distribution. |

### Evidence Boundaries

- **Boundaries:** Covers Metropolis sampling principles from MacKay Ch. 29; mixing time can still be slow in multimodal or tightly correlated spaces.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/ch29_monte_carlo_mcmc.txt: Chapter 29 Monte Carlo Methods
