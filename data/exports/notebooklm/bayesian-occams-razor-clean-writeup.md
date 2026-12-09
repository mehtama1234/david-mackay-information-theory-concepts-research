# Why Automatic Occam's Razor Penalizes Over-Flexible Models Without Ad-Hoc Tweaks — Clean Companion Writeup

> **Domain:** `david-mackay-information-theory-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why should a simple explanation beat a complicated one when both fit the data we have?

Every model has a fixed total probability budget of one to spread over all outcomes it predicts. A complicated model can guess almost any pattern, so it spreads that budget thinly. A simple model concentrates its budget on a narrow set of outcomes and earns more credit when the data lands there. If the data falls outside what the simple model can predict, the simple model earns almost zero credit and the richer model wins.

## 2. 5-Rung Why-Ladder
1. **What changed:** Model comparison integrates the likelihood over all allowed settings of a model (the marginal evidence) instead of comparing only each model's single best-fit peak.
2. **Why it helps:** A model that can predict every conceivable dataset must spread its total probability mass thinly over all of them, giving lower probability to the one dataset actually observed.
3. **Why that matters:** With finite data, judging models solely by peak fit always crowns the most complex curve and fails on fresh observations.
4. **Simple picture:** A weather forecaster who predicts 'rain or shine or snow' is never completely wrong, but earns less credit on a rainy day than a forecaster who bet specifically on rain.
5. **What would disprove it:** If the true pattern really requires extra complexity and enough data is collected, the simpler model's prediction probability collapses and the richer model wins the evidence integral.

## 3. Analogy & Where It Breaks
- **Familiar example:** Betting $100 on one horse pays far more if it wins than spreading $1 across all hundred horses in the race.
- **Where it breaks:** Racetrack odds are set by a bookmaker, whereas probability conservation is an exact mathematical identity over all possible datasets.

## 4. Active-Recall Transfer Check
- **Scenario:** Two doctors explain a patient's fever: Doctor A predicts one specific infection with exact symptoms; Doctor B lists twenty possible causes. All of Doctor A's predicted symptoms appear. Who gets stronger evidential support?
- **Question:** *Which doctor earns stronger evidential support on the observed symptoms, and what new observation would flip the winner?*
- **Strong answer:** Explains that total predictive probability is conserved, so Doctor A's narrower prediction earns higher evidence when confirmed.
- **Common misconception:** Thinks the more complex hypothesis always wins because it can match every observation equally well.
