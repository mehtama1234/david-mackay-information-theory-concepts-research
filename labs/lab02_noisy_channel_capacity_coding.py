"""Zero-GPU Lab 02: Noisy Channel Capacity & Block Coding (Information)."""
from __future__ import annotations

import math
import random


def _h2(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def simulate() -> dict:
    f = 0.05
    bsc_capacity = 1.0 - _h2(f)
    rep3_rate = 1.0 / 3.0
    hamming74_rate = 4.0 / 7.0

    # Analytical single-block error probabilities for correcting <=1 bit flip on BSC(f)
    # 3-bit repetition fails if >=2 bits flip out of 3
    rep3_block_err = 3 * (f ** 2) * (1 - f) + (f ** 3)
    # Hamming(7,4) fails if >=2 bits flip out of 7
    p_no_err = (1 - f) ** 7
    p_one_err = 7 * f * ((1 - f) ** 6)
    hamming_block_err = 1.0 - (p_no_err + p_one_err)

    # Deterministic Monte Carlo check with fixed seed
    rng = random.Random(42)
    trials = 5000
    hamming_mc_err = sum(
        1 for _ in range(trials) if sum(1 for _ in range(7) if rng.random() < f) >= 2
    ) / trials

    assert hamming74_rate > rep3_rate
    assert hamming74_rate < bsc_capacity

    return {
        "lab_id": "lab02_noisy_channel_capacity_coding",
        "topic": "Noisy Channel Capacity & Block Coding",
        "fundamental_limit": "information",
        "metrics": {
            "bsc_flip_prob": f,
            "channel_capacity_C": round(bsc_capacity, 4),
            "rep3_rate": round(rep3_rate, 4),
            "hamming74_rate": round(hamming74_rate, 4),
            "rep3_block_err": round(rep3_block_err, 4),
            "hamming74_block_err": round(hamming_block_err, 4),
            "hamming74_mc_err": round(hamming_mc_err, 4),
        },
        "takeaway": "Hamming(7,4) achieves 1.71x the data rate of 3-bit repetition while correcting every 1-bit flip below Shannon capacity C.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
