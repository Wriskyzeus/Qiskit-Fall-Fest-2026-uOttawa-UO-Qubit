# Contributing

This is a fork of a collaborative Qiskit Fall Fest research project. Preserve the original authorship and experimental record.

## Local validation

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
python -m pytest
```

## Change guidelines

- Prefer focused branches and pull requests for changes to physics algorithms, execution, or analysis.
- State whether a modification changes numerical results, hardware behavior, or documentation only.
- Preserve the original records in `reported_results/`. Label new datasets distinctly and retain provenance.
- Update figures and scientific claims only when supported by independently checked output.
- Keep IBM tokens, private account metadata, build outputs, and Python cache files out of commits.
- Document any environment version constraints discovered through testing.
- Preserve team attribution; being the fork owner does not imply sole authorship.

This repository does not currently declare a license. Do not presume unrestricted reuse rights for every included dataset, external report, presentation, or image.
