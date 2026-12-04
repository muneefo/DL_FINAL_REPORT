# Source and result provenance

The original GPL license remains in `LICENSE`. Do not present the baseline as newly written team code.

| Files | Provenance / role |
|---|---|
| `lib/functions.py`, `lib/learnable_parameters.py`, `lib/simulation_parameters.py` | Baseline-derived physical model, parameterization and simulation configuration; local modifications are included in the imported reproduction workspace. |
| `methods/baseline.py`, `methods/supervised_learning.py`, `methods/unsupervised_learning.py`, sequential scripts | Baseline-derived execution scripts and local reproduction configuration. |
| `methods/show_results.py`, reference runner | Reproduction reporting/orchestration helpers. |
| `final-report-work/lib/functions.py`, `learnable_parameters.py`, `simulation_parameters.py` | Extended copies of baseline-derived components. |
| `final-report-work/lib/acquisition.py`, `identifiability.py`, `scene_pool.py`, `hardware.py`, `validated_evaluation.py` | Team-extension implementation and diagnostics, with disclosed AI assistance. |
| `final-report-work/methods/` | Extension experiment, validation and orchestration scripts; per-run source snapshots identify the executed versions. |
| `reports/` | Manuscript, plotting, table generation and packaging. Historical generators are distinct from the maintained final source. |

Baseline repository: https://github.com/josemateosramos/SSLISAC. Primary paper DOI: 10.1109/ICMLCN59089.2024.10624785. Earlier team repository: https://github.com/andrewliang-uwcs/867-deep-learning.

The exact baseline commit accessed was not stored. Do not substitute a later upstream head. The repository was imported as a snapshot, so its commit authors are not a reconstruction of individual scientific contributions. Retain authentic earlier history when documenting member contributions.

Experiment logs, raw arrays, source snapshots, checksums, and trained model/optimizer checkpoints are retained. Cleanup relocates import/planning material and removes empty runner logs; it does not alter the reported experiment arrays or rewrite their history. See the report's contribution and AI-assistance statement for the declared scope of assistance.
