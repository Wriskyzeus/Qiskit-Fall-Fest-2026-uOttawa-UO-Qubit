# Code architecture and experiment boundaries

The repository contains a reusable `qfest` physics package, hardware-specific utilities, experiment entry points, and archived research outputs.

## Primary code paths

| Component | Purpose |
|---|---|
| `src/qfest/tfim.py` | Circuit construction and Trotter simulation |
| `src/qfest/ed.py` | Exact diagonalization reference |
| `src/qfest/extrapolation.py` | Linear, Richardson and exponential extrapolators |
| `src/qfest/mpf.py` | Multi-product formula helpers |
| `src/qfest/noise.py` | Simple and backend-derived Qiskit Aer noise models |
| `src/qfest/iceberg.py` | Iceberg-code simulation research |
| `src/qfest/results.py` | JSON result serialization |
| `hardware.py` | Hardware-aware backend selection, layout, and folding utilities |
| `experiments/zne_time_sweep_ibm.py` | Main IBM hardware sweep entry point: plan, submit, analyze |
| `experiments/plot_readme_figures.py` | Figures used in the README |
| `experiments/plot_zne_summary.py` | Hardware ZNE summary plots |

The older root-level `zne_time_sweep_ibm.py` implementation and unfinished `src/qfest/hardware.py` and `src/qfest/plots.py` placeholders were removed to avoid multiple, misleading interfaces. Their earlier content remains available in Git history.

## Result provenance

- `reported_results/`: archived measurements and published analysis figures. Preserve these as the historic record.
- `first_try_results/`: development runs that were not used for the final numerical claims.
- `results/`: working outputs of local commands; do not assume they are the same as the reported hardware runs.

## Quality checks

On Python 3.12, install dependencies and run:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
python -c "from qiskit_aer import AerSimulator; print('Aer import OK')"
python -m pytest -v
```

The tests cover exact-diagonalization reference values, Trotter convergence, folding equivalence and gate-count scaling, and multi-product formulas. They do **not** independently rerun IBM hardware jobs. A test pass should not be interpreted as fresh hardware validation.

## Hardware precautions

A new `submit` operation contacts an IBM Quantum backend and can consume billed or limited hardware time. Use archived JSON for offline analysis unless a new hardware experiment is specifically intended. Never commit a token.
