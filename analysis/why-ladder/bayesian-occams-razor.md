# Why Automatic Occam's Razor Penalizes Over-Flexible Models Without Ad-Hoc Tweaks

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mackay-bayesian-occams-razor`
- **Kind:** `textbook_chapter`
- **Source:** `raw-material/sources/ch20_28_bayesian_occams_razor.txt`
- **SHA-256:** `858ed697561bb892ee64c37149a67188618800042bffdbd1fec299131aa2b171`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Model comparison integrates the likelihood over all allowed settings of a model (the marginal evidence) instead of comparing only each model's single best-fit peak.
2. **Why it helps:** A model that can predict every conceivable dataset must spread its total probability mass thinly over all of them, giving lower probability to the one dataset actually observed.
3. **Why that matters (`sample_support` limit):** With finite data, judging models solely by peak fit always crowns the most complex curve and fails on fresh observations.
4. **Simple picture:** A weather forecaster who predicts 'rain or shine or snow' is never completely wrong, but earns less credit on a rainy day than a forecaster who bet specifically on rain.
5. **Disproof test:** If the true pattern really requires extra complexity and enough data is collected, the simpler model's prediction probability collapses and the richer model wins the evidence integral.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `budget`, `guess`, `spread`, `credit`, `simple`
- **Question & purpose:** Why should a simple explanation beat a complicated one when both fit the data we have?
- **Plain answer:** Every model has a fixed total probability budget of one to spread over all outcomes it predicts. A complicated model can guess almost any pattern, so it spreads that budget thinly. A simple model concentrates its budget on a narrow set of outcomes and earns more credit when the data lands there.
- **Answer-changing condition:** If the data falls outside what the simple model can predict, the simple model earns almost zero credit and the richer model wins.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Betting $100 on one horse pays far more if it wins than spreading $1 across all hundred horses in the race.
- **What the analogy does NOT preserve:** Racetrack odds are set by a bookmaker, whereas probability conservation is an exact mathematical identity over all possible datasets.
- **Unfamiliar transfer puzzle:** Two doctors explain a patient's fever: Doctor A predicts one specific infection with exact symptoms; Doctor B lists twenty possible causes. All of Doctor A's predicted symptoms appear. Who gets stronger evidential support?
- **Same mechanism:** Concentrating predictive mass on the observed outcome yields higher marginal evidence than spreading mass across twenty vague alternatives.

### Transfer Rubric

- **Strong:** Explains that total predictive probability is conserved, so Doctor A's narrower prediction earns higher evidence when confirmed.
- **Partial:** Says simpler explanations are preferable by taste without invoking probability conservation.
- **Misconception:** Thinks the more complex hypothesis always wins because it can match every observation equally well.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Marginal likelihood (model evidence)** | The average probability a model assigns to the observed dataset across all its plausible internal settings. |
| **Occam factor** | The automatic volume ratio penalizing how much a model's parameter space had to shrink to fit the data. |

### Evidence Boundaries

- **Boundaries:** Covers marginal evidence from MacKay Ch. 28; results depend on choosing sensible prior ranges over model settings.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/ch20_28_bayesian_occams_razor.txt: Chapter 28 Model Comparison and Occam's Razor
