#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for David MacKay Information Theory."""
from __future__ import annotations

import heapq
import json
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_shannon_vs_huffman() -> dict:
    probs = {"A": 0.50, "B": 0.25, "C": 0.125, "D": 0.0625, "E": 0.0625}
    H = -sum(p * math.log2(p) for p in probs.values())
    # Huffman lengths
    heap = [[p, [sym, ""]] for sym, p in probs.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for pair in lo[1:]:
            pair[1] = "0" + pair[1]
        for pair in hi[1:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])
    codes = dict(heap[0][1:])
    huff_avg = sum(probs[s] * len(c) for s, c in codes.items())
    fixed_avg = math.ceil(math.log2(len(probs)))
    # Wrong uniform model Q=0.2 cross-entropy
    wrong_avg = -sum(p * math.log2(0.2) for p in probs.values())
    return {
        "id": "shannon_vs_huffman",
        "title": "Experiment 1: Shannon Floor vs Huffman vs Fixed vs Mismatched Code",
        "limit": "information",
        "finding": f"Huffman achieves {huff_avg:.3f} bits/symbol (matching Shannon floor {H:.3f}), beating fixed-width ({fixed_avg:.3f}) and uniform-guess coding ({wrong_avg:.3f}).",
        "chart_title": "Average Bits per Symbol (lower is better)",
        "bars": [
            {"label": "Fixed-width (3-bit)", "value": fixed_avg, "display": f"{fixed_avg:.3f} bits", "highlight": False},
            {"label": "Mismatched uniform guess", "value": round(wrong_avg, 3), "display": f"{wrong_avg:.3f} bits", "highlight": False},
            {"label": "Huffman code", "value": round(huff_avg, 3), "display": f"{huff_avg:.3f} bits", "highlight": True},
            {"label": "Shannon entropy floor H(X)", "value": round(H, 3), "display": f"{H:.3f} bits", "highlight": True},
        ],
    }


def exp_noisy_channel() -> dict:
    # Binary symmetric channel f=0.05: compare uncoded, R3 repetition (rate 1/3), Hamming(7,4) (rate 4/7)
    f = 0.05
    p_uncoded = f
    p_r3 = 3 * (f ** 2) * (1 - f) + (f ** 3)  # block error for 1 bit
    # Hamming(7,4) block error = P(>=2 flips in 7 bits); per-bit approx ~ (1 - (1-f)^7 - 7f(1-f)^6) / 4
    p_h74_block = 1.0 - ((1 - f) ** 7 + 7 * f * ((1 - f) ** 6))
    p_h74_bit = p_h74_block / 4.0
    return {
        "id": "noisy_channel_codes",
        "title": "Experiment 2: Noisy Channel (5% Flip Rate) — Rate vs Bit Error",
        "limit": "information",
        "finding": f"At 5% bit-flip noise, Hamming(7,4) cuts bit error to {p_h74_bit*100:.2f}% while keeping 4/7=57% rate, vs R3 repetition at {p_r3*100:.2f}% with only 33% rate.",
        "chart_title": "Residual Bit Error Rate (%) at 5% Channel Noise (lower is better)",
        "bars": [
            {"label": "Uncoded (rate 1.00)", "value": round(p_uncoded * 100, 3), "display": f"{p_uncoded*100:.2f}%", "highlight": False},
            {"label": "Repetition R3 (rate 0.33)", "value": round(p_r3 * 100, 3), "display": f"{p_r3*100:.2f}%", "highlight": False},
            {"label": "Hamming(7,4) (rate 0.57)", "value": round(p_h74_bit * 100, 3), "display": f"{p_h74_bit*100:.2f}%", "highlight": True},
        ],
    }


def exp_occams_razor() -> dict:
    # Compare marginal likelihood log P(D|M) for linear (true) vs degree-5 polynomial on 12 noisy points
    rng = random.Random(42)
    xs = [-1.0 + 2.0 * i / 11.0 for i in range(12)]
    ys = [1.5 * x + 0.5 + rng.gauss(0, 0.25) for x in xs]
    sigma2 = 0.25 ** 2
    alpha = 1.0  # prior precision

    def log_evidence(deg: int) -> float:
        # Exact Gaussian linear model log marginal likelihood via Cholesky/Gaussian elimination
        m = deg + 1
        phi = [[x ** k for k in range(m)] for x in xs]
        # A = alpha*I + (1/sigma2) Phi^T Phi
        A = [[(alpha if i == j else 0.0) + sum(phi[n][i] * phi[n][j] for n in range(len(xs))) / sigma2 for j in range(m)] for i in range(m)]
        b = [sum(phi[n][i] * ys[n] for n in range(len(xs))) / sigma2 for i in range(m)]
        # Solve A w = b and compute log det A via Gaussian elimination
        M = [row[:] + [b[i]] for i, row in enumerate(A)]
        log_det = 0.0
        for i in range(m):
            piv = M[i][i]
            log_det += math.log(abs(piv))
            for j in range(i, m + 1):
                M[i][j] /= piv
            for k in range(m):
                if k != i:
                    fac = M[k][i]
                    for j in range(i, m + 1):
                        M[k][j] -= fac * M[i][j]
        w = [M[i][m] for i in range(m)]
        rss = sum((ys[n] - sum(phi[n][j] * w[j] for j in range(m))) ** 2 for n in range(len(xs)))
        pen = alpha * sum(wi * wi for wi in w)
        return 0.5 * (m * math.log(alpha) - len(xs) * math.log(2 * math.pi * sigma2) - rss / sigma2 - pen - log_det)

    ev_const = log_evidence(0)
    ev_lin = log_evidence(1)
    ev_poly5 = log_evidence(5)
    # Shift to positive relative log-evidence score for clean bar chart
    base = min(ev_const, ev_lin, ev_poly5) - 1.0
    return {
        "id": "bayesian_occams_razor",
        "title": "Experiment 3: Marginal Evidence Automatically Prefers True Linear Model",
        "limit": "sample_support",
        "finding": f"Log evidence peaks at degree-1 ({ev_lin:.2f}), beating both underfit degree-0 ({ev_const:.2f}) and over-flexible degree-5 ({ev_poly5:.2f}) without a holdout set.",
        "chart_title": "Relative Log Marginal Evidence Above Baseline (higher is better)",
        "bars": [
            {"label": "Degree-0 (too simple)", "value": round(ev_const - base, 2), "display": f"log E = {ev_const:.2f}", "highlight": False},
            {"label": "Degree-1 (true linear)", "value": round(ev_lin - base, 2), "display": f"log E = {ev_lin:.2f}", "highlight": True},
            {"label": "Degree-5 (too flexible)", "value": round(ev_poly5 - base, 2), "display": f"log E = {ev_poly5:.2f}", "highlight": False},
        ],
    }


def main() -> int:
    results = {"experiments": [exp_shannon_vs_huffman(), exp_noisy_channel(), exp_occams_razor()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} MacKay lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
