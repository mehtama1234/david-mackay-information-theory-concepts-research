"""Zero-GPU Lab 06: Variational Free Energy Bound (Waiting or Movement)."""
from __future__ import annotations

import math


def _mean_field_gaussian_2d(rho: float) -> dict:
    """Compare exact correlated 2D Gaussian P ~ N(0, [[1, rho], [rho, 1]])
    against optimal factored mean-field Q(z1)Q(z2).

    Precision matrix Lambda = Sigma^{-1} = 1/(1 - rho^2) * [[1, -rho], [-rho, 1]].
    True marginal variance of each coordinate is 1.0.
    Optimal mean-field factor variance is 1 / Lambda_ii = 1 - rho^2.
    KL(Q || P) = -0.5 * log(1 - rho^2) >= 0.
    """
    true_var = 1.0
    mf_var = 1.0 - rho * rho
    kl_gap = -0.5 * math.log(1.0 - rho * rho)
    # Normalization constant log Z of unnormalized exp(-0.5 * z^T Lambda z)
    log_z = math.log(2.0 * math.pi) + 0.5 * math.log(1.0 - rho * rho)
    elbo = log_z - kl_gap
    return {
        "rho": rho,
        "log_z": round(log_z, 6),
        "elbo": round(elbo, 6),
        "kl_gap": round(kl_gap, 6),
        "true_marginal_var": true_var,
        "mean_field_var": round(mf_var, 6),
        "bound_holds": elbo <= log_z + 1e-12,
    }


def simulate() -> dict:
    # Parameter sweep / crossover failure-boundary check across correlation rho
    sweep = [_mean_field_gaussian_2d(rho) for rho in [0.0, 0.3, 0.6, 0.9, 0.98]]

    assert all(row["bound_holds"] for row in sweep)
    assert sweep[0]["kl_gap"] == 0.0 and sweep[0]["mean_field_var"] == 1.0
    assert sweep[-1]["kl_gap"] > 1.5
    assert sweep[-1]["mean_field_var"] < 0.05  # severe uncertainty underestimation

    return {
        "lab_id": "lab06_variational_free_energy_bound",
        "topic": "Variational Free Energy Bound",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "exact_at_rho_0_kl_gap": sweep[0]["kl_gap"],
            "elbo_always_le_log_z": all(r["bound_holds"] for r in sweep),
            "kl_gap_at_rho_0_98": sweep[-1]["kl_gap"],
            "mean_field_var_at_rho_0_98": sweep[-1]["mean_field_var"],
            "sweep_summary": sweep,
        },
        "takeaway": "Variational ELBO always lower-bounds log Z, hitting zero gap at rho=0, but as correlation approaches 1.0 the factored mean-field variance collapses toward zero.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
