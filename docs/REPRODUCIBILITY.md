# Reproducibility and execution

This repository supports **offline analysis** of saved IBM quantum-processor measurements and **new quantum-hardware execution**. Offline analysis requires no IBM account or QPU time. New runs require credentials and may incur usage charges.

## Local environment

The project declares Python 3.10+ in `pyproject.toml`. From the root of a fresh checkout:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest
```

Dependencies are not currently locked to exact tested versions. If an API compatibility issue occurs, note the installed package versions before changing scientific code.

## Recreate figures from archived hardware measurements

```bash
python experiments/plot_zne_summary.py
python experiments/plot_readme_figures.py
```

Both scripts read `reported_results/*.json` and write figures to `reported_results/figs/`. Existing figures in that directory are part of the published record; make a copy if you need a before/after comparison.

To recompute estimates from the stored measurements without a QPU:

```bash
python experiments/zne_time_sweep_ibm.py analyze --from-json reported_results/zne_time_sweep_ibm_h1_ibm_quebec_lam1-2-3-4-5.json
```

This command produces working analysis outputs under `results/`.

### Dataset provenance

| Folder or file | Description |
|---|---|
| `reported_results/zne_time_sweep_ibm_h1_ibm_quebec.json` | h/J = 1, first hardware run, λ = 1, 3, 5 |
| `reported_results/zne_time_sweep_ibm_h1_ibm_quebec_lam1-2-3-4-5.json` | h/J = 1, repeat hardware run, λ = 1–5 |
| `reported_results/zne_time_sweep_ibm_h2_ibm_quebec_lam1-2-3-4-5.json` | h/J = 2 hardware run, λ = 1–5 |
| `first_try_results/` | Development runs; not substituted for published hardware results |
| `results/` | Working outputs and supporting Trotter data |

The metric used for comparison is the mean absolute deviation from exact diagonalization over Mz, Mx, and Mzz at four time points, with uncertainties and fit tests described in [RESULTS.md](RESULTS.md).

## New experiments

Before using real quantum hardware, read [HARDWARE.md](HARDWARE.md) and review the command-line help:

```bash
python experiments/zne_time_sweep_ibm.py --help
python experiments/zne_time_sweep_ibm.py plan --fake
```

The script also has `submit` and `analyze` subcommands. A real `submit` operation requires an authorized IBM Quantum account and may be billable. The archived `ibm_quebec` backend or its calibration conditions may no longer be available.

Never commit IBM tokens, private environment files, or account credentials. Keep them in a local environment or credential manager; `.env` is ignored by Git.

## Interpreting reproduced findings

Offline reproduction reprocesses **historic measurements**. It is not equivalent to collecting new data at current calibration conditions. Results concern a specific device and small sample of conditions; the reported improvement is empirical, and there is no quantum-advantage claim.
