"""Regression checks for archived IBM measurements used in README tables.

These tests inspect the saved historical measurements. They do not submit a QPU
job or independently establish a new scientific result.
"""

import json
from pathlib import Path

import numpy as np
import pytest

RESULTS = Path(__file__).resolve().parents[1] / "reported_results"
OBSERVABLES = ("Mz", "Mx", "Mzz")

RUNS = [
    ("zne_time_sweep_ibm_h1_ibm_quebec.json", 1.0, (1, 3, 5),
     (0.142, 0.105, 0.059, 0.033)),
    ("zne_time_sweep_ibm_h1_ibm_quebec_lam1-2-3-4-5.json", 1.0, (1, 2, 3, 4, 5),
     (0.145, 0.118, 0.061, 0.029)),
    ("zne_time_sweep_ibm_h2_ibm_quebec_lam1-2-3-4-5.json", 2.0, (1, 2, 3, 4, 5),
     (0.114, 0.095, 0.050, 0.030)),
]


@pytest.mark.parametrize("filename,h,noise_factors,expected", RUNS)
def test_archived_results_match_reported_summary(filename, h, noise_factors, expected):
    data = json.loads((RESULTS / filename).read_text(encoding="utf-8"))
    params = data["params"]

    assert params["n"] == 12
    assert params["h"] == h
    assert params["shots"] == 4000
    assert tuple(params["noise_factors"]) == noise_factors
    assert data["t"] == [0.5, 1.0, 1.5, 2.0]

    estimators = data["observables"]["estimators"]
    for method, reported in zip(("raw", "linear", "richardson", "exponential"), expected):
        errors = np.concatenate([
            np.asarray(estimators[method][key]["abs_err"], dtype=float)
            for key in OBSERVABLES
        ])
        assert errors.shape == (12,)
        assert np.isfinite(errors).all()
        assert (errors >= 0).all()
        assert float(errors.mean()) == pytest.approx(reported, abs=0.00051)

    raw = np.mean([
        np.mean(estimators["raw"][key]["abs_err"]) for key in OBSERVABLES
    ])
    exponential = np.mean([
        np.mean(estimators["exponential"][key]["abs_err"]) for key in OBSERVABLES
    ])
    assert exponential < raw
