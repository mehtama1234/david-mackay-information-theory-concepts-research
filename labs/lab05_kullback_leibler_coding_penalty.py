"""Zero-GPU Lab 05: Kullback-Leibler Coding Penalty (Information)."""
from __future__ import annotations

import math


def _entropy_bits(p: list[float]) -> float:
    return -sum(pi * math.log2(pi) for pi in p if pi > 0.0)


def _cross_entropy_bits(p: list[float], q: list[float]) -> float:
    total = 0.0
    for pi, qi in zip(p, q):
        if pi > 0.0:
            if qi <= 0.0:
                return math.inf
            total -= pi * math.log2(qi)
    return total


def _kl_bits(p: list[float], q: list[float]) -> float:
    ce = _cross_entropy_bits(p, q)
    if math.isinf(ce):
        return math.inf
    return ce - _entropy_bits(p)


def simulate() -> dict:
    p = [0.5, 0.3, 0.2]
    h_p = _entropy_bits(p)

    # Exact match check and asymmetry check
    kl_match = _kl_bits(p, p)
    q_asym = [0.2, 0.5, 0.3]
    kl_pq = _kl_bits(p, q_asym)
    kl_qp = _kl_bits(q_asym, p)

    # Parameter sweep / crossover failure-boundary check:
    # Shrink Q(event 3) from 0.2 down to 0.0 while P(event 3) = 0.2.
    # Remaining mass (1 - q3) is split proportionally 5/8 and 3/8.
    sweep = []
    for q3 in [0.2, 0.1, 0.01, 0.001, 0.0]:
        rem = 1.0 - q3
        q = [rem * (0.5 / 0.8), rem * (0.3 / 0.8), q3]
        ce = _cross_entropy_bits(p, q)
        kl = _kl_bits(p, q)
        sweep.append({
            "q_rare": q3,
            "cross_entropy_bits": "inf" if math.isinf(ce) else round(ce, 6),
            "kl_penalty_bits": "inf" if math.isinf(kl) else round(kl, 6),
            "support_failure": math.isinf(kl),
        })

    assert abs(kl_match) < 1e-12
    assert kl_pq > 0.0 and kl_qp > 0.0
    assert abs(kl_pq - kl_qp) > 0.01
    assert sweep[0]["kl_penalty_bits"] == 0.0
    assert sweep[3]["kl_penalty_bits"] > 1.0
    assert sweep[4]["support_failure"] is True

    return {
        "lab_id": "lab05_kullback_leibler_coding_penalty",
        "topic": "Kullback-Leibler Coding Penalty",
        "fundamental_limit": "information",
        "metrics": {
            "true_entropy_bits": round(h_p, 6),
            "kl_exact_match": round(kl_match, 12),
            "kl_p_to_q": round(kl_pq, 6),
            "kl_q_to_p": round(kl_qp, 6),
            "asymmetry_gap": round(abs(kl_pq - kl_qp), 6),
            "sweep_summary": sweep,
        },
        "takeaway": "Mismatched codes pay exact non-negative extra bits D_KL(P||Q) above H(P), and assigning Q=0 to a positive-probability event triggers infinite coding penalty.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
