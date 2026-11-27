# UO-Qubit | Quantum Error Mitigation on IBM Hardware

**Qiskit Fall Fest 2026 · University of Ottawa · Collaborative research project**

We studied a 12-spin transverse-field Ising model (TFIM) on IBM's `ibm_quebec` quantum processor, testing whether **exponential zero-noise extrapolation (ZNE)** could recover more accurate magnetization and correlation estimates than raw measurements, linear extrapolation, or quadratic Richardson extrapolation.

**Measured outcome:** Across three recorded hardware runs, mean absolute error over three observables and four evolution times decreased from **0.114–0.145 (raw)** to **0.029–0.033 (exponential ZNE)**, a **3.8–5.0× reduction**. This is a device- and experiment-specific result, not a claim of quantum advantage.

![Mean error by estimator](reported_results/figs/readme_error_by_method.png)

## Engineering problem

As quantum circuits deepen, gate noise distorts measured observables. The experiment asks whether deliberately increasing two-qubit gate noise and extrapolating measurements back to zero noise can correct this distortion.

Our periodic 1D TFIM uses

$$H = -J\sum_i Z_i Z_{i+1} - h\sum_i X_i$$

We evolve the all-zero initial state at **h/J = 1 and 2**, with **t = 0.5, 1.0, 1.5, 2.0**, measuring RMS longitudinal magnetization (`Mz`), transverse magnetization (`Mx`), and nearest-neighbor correlation (`Mzz`).

## Implementation

1. **Reference:** Exact diagonalization establishes classically computed observables for validation.
2. **Circuit design:** Second-order Trotterization (Δt = 0.1) and a 12-qubit heavy-hex cycle reduce routing overhead.
3. **Hardware:** IBM Runtime execution combines readout error mitigation, Pauli twirling, and dynamical decoupling, as documented in the saved run records.
4. **Noise scaling:** Local two-qubit gate folding creates effective noise factors λ = 1–5 while preserving the intended ideal unitary.
5. **Extrapolation:** Raw values are compared with linear, quadratic Richardson, and exponential fits.
6. **Diagnostics:** Shot-noise uncertainties, χ² fit checks, exact-diagonalization comparisons, and repeat-run drift assess reliability.

See [hardware methodology](docs/HARDWARE.md), [full analysis](docs/RESULTS.md), and [reproducibility instructions](docs/REPRODUCIBILITY.md).

## Results

Mean absolute difference from exact diagonalization, averaged over the three observables and four time points (12 comparisons per run):

| Estimator | h/J = 1, run 1 | h/J = 1, run 2 | h/J = 2 |
|---|---:|---:|---:|
| Raw | 0.142 | 0.145 | 0.114 |
| Linear ZNE | 0.105 | 0.118 | 0.095 |
| Richardson (quadratic) | 0.059 | 0.061 | 0.050 |
| **Exponential ZNE (free asymptote)** | **0.033** | **0.029** | **0.030** |
| **Reduction relative to raw** | **4.4×** | **5.0×** | **3.8×** |

![Observables versus evolution time](reported_results/figs/readme_observables_vs_time.png)

![Repeatability and fit diagnostics](reported_results/figs/readme_validation.png)

### Limitations

The exponential model failed its reported fit test at **5 of 24** data points. An error floor around 0.02–0.03 remained; independent jobs also indicated roughly ±0.01 run-to-run device drift beyond shot noise. The experiment used **one processor and one system size**, and 12 spins remain classically tractable. These data do **not** establish quantum advantage or universal superiority of exponential ZNE. See [the results report](docs/RESULTS.md) for the full discussion.

## Reproduce from saved results

From the repository root, using Python 3.10+ in a virtual environment:

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest
python experiments/plot_zne_summary.py
python experiments/plot_readme_figures.py
```

To reanalyze an existing hardware run without submitting a new quantum job:

```bash
python experiments/zne_time_sweep_ibm.py analyze --from-json reported_results/zne_time_sweep_ibm_h1_ibm_quebec_lam1-2-3-4-5.json
```

See [REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) for environment requirements, stored-data provenance, and the distinction between offline analysis and fresh hardware execution.

## Repository map

| Path | Purpose |
|---|---|
| [`src/qfest/`](src/qfest/) | TFIM circuits, exact diagonalization, extrapolation, noise and supporting modules |
| [`hardware.py`](hardware.py) | Backend-aware layout, transpilation, folding, and hardware utilities |
| [`experiments/`](experiments/) | Hardware sweeps, offline analysis, figure generation |
| [`tests/`](tests/) | Physics and circuit checks |
| [`reported_results/`](reported_results/) | **Reported IBM hardware JSON and figures** |
| [`first_try_results/`](first_try_results/) | Earlier development experiments, not the reported result set |
| [`docs/RESULTS.md`](docs/RESULTS.md) | Detailed measurements, caveats, and references |
| [`docs/presentation/`](docs/presentation/) | Team presentation |
| [`TEAM.md`](TEAM.md) | Original team roles and project planning |

## Team and attribution

This is a **collaborative event project**. Ownership of this fork does not imply sole authorship.

| Contributor | Documented responsibility |
|---|---|
| David Granados | Team leadership, physics, integration |
| Boutaina El Hourri | IBM hardware |
| **Toufic Haddad** | **Noise models, plots, documentation** |
| Eli Levasseur | Iceberg simulation |
| Harshini Gungah | Classical baseline and numerics |

These descriptions follow the team's [assignment document](TEAM.md) and [individual briefs](docs/briefs/). Assignment records should not be read as line-by-line proof of authorship. The work builds on the [earlier technical investigation](docs/references/Simulation_of_Materials_for_Next-Generation_Energy_Devices.pdf); see [references](docs/RESULTS.md).

**Project status:** Research prototype with preserved experimental records; not a production system. No independent licensing statement is implied.
