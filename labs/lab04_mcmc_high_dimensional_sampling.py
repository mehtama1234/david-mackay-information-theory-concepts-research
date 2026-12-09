"""Zero-GPU Lab 04: MCMC High-Dimensional Sampling (Boundary Constraint)."""
from __future__ import annotations

import math
import random


def simulate() -> dict:
    # Unnormalized correlated 2D Gaussian: p*(x, y) = exp(-0.5 * (x^2 - 1.6*x*y + y^2) / (1 - 0.8^2))
    rho = 0.8
    inv_det = 1.0 / (1.0 - rho * rho)

    def log_p_star(x: float, y: float) -> float:
        return -0.5 * inv_det * (x * x - 2.0 * rho * x * y + y * y)

    rng = random.Random(2026)
    x, y = 0.0, 0.0
    burn_in = 1000
    steps = 12000
    step_scale = 0.8
    accepted = 0
    samples_x = []
    samples_y = []

    for i in range(burn_in + steps):
        xp = x + rng.gauss(0.0, step_scale)
        yp = y + rng.gauss(0.0, step_scale)
        log_alpha = log_p_star(xp, yp) - log_p_star(x, y)
        if log_alpha >= 0.0 or math.log(rng.random()) < log_alpha:
            x, y = xp, yp
            if i >= burn_in:
                accepted += 1
        if i >= burn_in:
            samples_x.append(x)
            samples_y.append(y)

    mean_x = sum(samples_x) / len(samples_x)
    var_x = sum((v - mean_x) ** 2 for v in samples_x) / len(samples_x)
    cov_xy = sum((vx - mean_x) * (vy - (sum(samples_y) / len(samples_y))) for vx, vy in zip(samples_x, samples_y)) / len(samples_x)
    accept_rate = accepted / steps

    assert abs(mean_x) < 0.15
    assert abs(var_x - 1.0) < 0.20

    return {
        "lab_id": "lab04_mcmc_high_dimensional_sampling",
        "topic": "MCMC High-Dimensional Sampling",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "samples_kept": steps,
            "acceptance_rate": round(accept_rate, 4),
            "est_mean_x": round(mean_x, 4),
            "est_var_x": round(var_x, 4),
            "est_cov_xy": round(cov_xy, 4),
            "true_cov_xy": rho,
        },
        "takeaway": "Metropolis-Hastings recovers the correlated distribution's mean, variance, and covariance using only unnormalized density ratios.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
