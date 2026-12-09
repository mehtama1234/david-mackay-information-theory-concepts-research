"""Zero-GPU Lab 01: Shannon Source Coding Limit (Information)."""
from __future__ import annotations

import math


def simulate() -> dict:
    probs = {"calm": 0.90, "gust": 0.05, "gale": 0.03, "storm": 0.02}
    entropy_bits = -sum(p * math.log2(p) for p in probs.values())
    fixed_bits = 2.0
    # Optimal prefix-free Huffman codebook: calm=0 (1b), gust=10 (2b), gale=110 (3b), storm=111 (3b)
    huffman_lengths = {"calm": 1, "gust": 2, "gale": 3, "storm": 3}
    kraft_sum = sum(2.0 ** (-l) for l in huffman_lengths.values())
    avg_huffman_bits = sum(probs[k] * huffman_lengths[k] for k in probs)
    savings_pct = (1.0 - avg_huffman_bits / fixed_bits) * 100.0

    assert kraft_sum <= 1.0 + 1e-12
    assert entropy_bits <= avg_huffman_bits < entropy_bits + 1.0

    return {
        "lab_id": "lab01_shannon_source_coding_limit",
        "topic": "Shannon Source Coding Limit",
        "fundamental_limit": "information",
        "metrics": {
            "shannon_entropy_bits": round(entropy_bits, 4),
            "huffman_avg_bits": round(avg_huffman_bits, 4),
            "fixed_width_bits": fixed_bits,
            "kraft_sum": round(kraft_sum, 4),
            "bitrate_savings_pct": round(savings_pct, 2),
        },
        "takeaway": "Skewed probabilities let prefix-free codes approach Shannon entropy H(X) while Kraft's inequality blocks lossless compression below H(X).",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
