# Position Supervision and Active Label Selection in Semi-Supervised ISAC Array Calibration

**CISC 867, Queen's University** — Muneef Mohammed, Andrew Liang, Mohammad Al-Shammeri.

Reproduction of semi-supervised integrated sensing and communication (ISAC), followed by a controlled evaluation of identifiability-guided position-label acquisition. The experiments establish the archived SSL reproduction; acquisition superiority is not established under the tested model and budgets.

## Final submission

- [Final report PDF](reports/final/final_report.pdf)
- [Editable LaTeX](reports/final/final_report.tex) and [BibTeX](reports/final/refs.bib)
- [Overleaf source ZIP](reports/final/final_report_source.zip) — directly downloadable, no Git LFS required
- [Submission guide](docs/SUBMISSION.md) and [source provenance](docs/PROVENANCE.md)

## Verify the main results without training

Python 3.10+ is sufficient; this command uses only the standard library:

```sh
git clone https://github.com/muneefo/DL_FINAL_REPORT.git
cd DL_FINAL_REPORT
python reports/make_submission_tables.py
```

This regenerates **Table I's five-model independent-test comparison** and **Table V's four ablations** in `reports/submission_tables/` as CSV and LaTeX. It reads committed evidence and does not import PyTorch, start training, or modify the manuscript. CSV probabilities are fractions; the generated main-table LaTeX uses percentages as in the report.

## Build the paper

Install a TeX distribution with pdfLaTeX, BibTeX, IEEEtran, PGFPlots, and balance (or use Overleaf), then run:

```sh
python reports/build_final_report.py
```

This compiles the maintained LaTeX into `reports/final/final_report.pdf` and refreshes the source ZIP. It never regenerates the paper's prose from an older draft. All scientific plots and diagrams are embedded in the LaTeX.

## Code and evidence map

| Path | Purpose |
|---|---|
| `lib/`, `methods/` | Baseline-derived reproduction implementation and plotting scripts |
| `results/` | Archived reproduction results, including the three 85,000-update runs |
| `final-report-work/lib/`, `final-report-work/methods/` | Active acquisition, hardware studies and independent evaluation |
| `final-report-work/methods/data/` | Fixed scene pools |
| `final-report-work/methods/results/` | Raw runs, checkpoints, evaluation arrays, logs and provenance snapshots |
| `reports/final/` | Authoritative final manuscript, PDF and source archive |
| `reports/submission_tables/` | Generated final main and ablation tables |
| `reports/updated_report.tex` | Historical midterm draft, not the final manuscript |
| `deliverables/` | Historical reproducibility bundles and checksums |
| `docs/archive/` | Superseded planning notes, import metadata and historical downloads |

The corrected 50-run cohort is `final_stage_20261108-142922`; the 126-run hardware study is `hardware_study_20261108-160301`. Independent evaluation, the fresh allocation sweep, SNR transfer and localization are under `course_completion_20261109-133839`. These folders are inside `final-report-work/methods/results/`.

## Full simulation environment

```sh
python -m venv .venv
# Activate .venv for your operating system.
python -m pip install -r requirements.txt
```

Pins describe the original Python 3.10 environment. CUDA training used PyTorch 2.5.1+cu121 on an RTX 4090; the recorded environment is in `final-report-work/methods/results/hardware_study_20261108-160301/environment.txt`. Install the appropriate PyTorch build for your hardware. Full-budget training is expensive and unnecessary for checking the saved results. See [extension instructions](final-report-work/README.md) for bounded smoke checks and explicit training commands.

Individual result files are committed directly. Historical large ZIP bundles use Git LFS: install Git LFS and run `git lfs pull` only when those bundles are needed. Archived snapshots and nonempty execution logs are retained as provenance.

## Interpretation and reproducibility

- Inherited reproduction evaluation and independent frozen-point evaluation are different protocols; their numbers are not interchangeable.
- Archived SSL contains 1,000 SL + 84,000 UL updates; its training seed was not stored. Do not assign it seed 42 retroactively.
- The fresh sweep uses seed 42 for 100/500/1,000/5,000 SL updates; the additional zero-supervision reference uses seed 10.
- Supervised updates, scene exposures and unique acquired positions measure different costs.
- Frame intervals, optimization-seed intervals and hardware-draw intervals describe different uncertainty.
- The original imported Git history does not establish individual contributions; retain authentic earlier history. Shared contributions and AI assistance are disclosed in the report.

## Attribution

The baseline is [josemateosramos/SSLISAC](https://github.com/josemateosramos/SSLISAC), associated with Mateos-Ramos et al., *Semi-Supervised End-to-End Learning for Integrated Sensing and Communications*, IEEE ICMLCN 2024, DOI 10.1109/ICMLCN59089.2024.10624785. The earlier team extension is [andrewliang-uwcs/867-deep-learning](https://github.com/andrewliang-uwcs/867-deep-learning). See [LICENSE](LICENSE) and [PROVENANCE.md](docs/PROVENANCE.md). The original accessed baseline revision was not recorded and is not inferred from a later repository head.
