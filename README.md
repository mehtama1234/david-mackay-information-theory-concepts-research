# David MacKay: Information Theory, Pattern Recognition, and Neural Networks

Source-pinned first-principles research lab for **Sir David J.C. MacKay's** Cambridge course and textbook *Information Theory, Inference, and Learning Algorithms*.

- Official Cambridge site: https://www.inference.org.uk/itprnn/book.html
- Working standard: [`AGENTS.md`](AGENTS.md) (Research-Signals provenance + 5-Rung Why-Ladder + MML 3-Layer contract).

## Quick Verification

```bash
python3 scripts/why_ladder.py validate-all analysis/why-ladder
python3 experiments/run_all.py
python3 scripts/build_site.py
python3 scripts/verify_site.py
```
