# Active calibration and independent ISAC evaluation

This directory contains the extended experiment implementation and the saved evidence used by the [final report](../reports/final/final_report.pdf). Run the following commands from the **repository root**, not from this subdirectory.

## Fast evidence check

```sh
python reports/make_submission_tables.py
```

This uses only Python's standard library. The independent test comparison includes nominal/known hardware controls and archived SL/UL/SSL; acquisition ablations use the corrected independent-test values.

## Small model checks

Install the repository's pinned simulation dependencies first. Select the smoke preset before invoking checks:

```sh
# Bash
export ISAC_RUN_MODE=smoke
export ISAC_SEED=42
python final-report-work/methods/check_hardware.py
python final-report-work/methods/check_validated_evaluation.py
```

In PowerShell use `$env:ISAC_RUN_MODE = "smoke"` and `$env:ISAC_SEED = "42"` instead of `export`. The model configuration selects CUDA when available and CPU otherwise. To exercise CPU on a CUDA machine, set `CUDA_VISIBLE_DEVICES=-1` before starting Python. The current cleanup tested saved-evidence table generation; it does not claim a fresh PyTorch receiver smoke run.

## Explicit fresh training

With simulation dependencies installed, the following starts an expensive new 85,000-update run, storing output separately from the reported cohort:

```sh
python final-report-work/methods/train_fraction.py --supervised 1000 --total 85000 --seed 42 --output final-report-work/methods/results/new_seed42_run
```

Use `ISAC_RUN_MODE=paper` for published physical settings and `--total 4 --supervised 2` with the smoke preset only for functionality checks. The runner supports checkpoint/resume; saved configurations distinguish update counts from unique fixed-pool label queries.

## Saved cohorts

- `methods/results/final_stage_20261108-142922/`: corrected fixed-array cohort manifests/logs; its 50 training NPZs are in `methods/results/`.
- `methods/results/hardware_study_20261108-160301/`: 126 training runs over three arrays, two coverages, three optimization seeds and seven variants.
- `methods/results/course_completion_20261109-133839/`: independent evaluation, allocation models, SNR transfer, localization arrays, source snapshots and completion state.

The older October pilot results remain available for provenance; they are not substitutes for the corrected cohorts. Earlier checkpoints can have aliased parameter histories and scoring-related random-stream differences. The previous detailed README is archived at [docs/archive/EXTENSION_README_20261116.md](../docs/archive/EXTENSION_README_20261116.md); it contains superseded defaults and pending-work notes.
