# Submission guide

## Files to submit

1. `reports/final/final_report.pdf` — final compiled IEEE paper.
2. Repository URL: https://github.com/muneefo/DL_FINAL_REPORT.
3. `reports/final/final_report_source.zip` — editable Overleaf package if requested.
4. Presentation and demonstration deliverables required by the course, supplied by the team separately.

## Reproduce the key tables

Run `python reports/make_submission_tables.py` from the repository root. It uses saved evidence and the Python standard library. Outputs are `reports/submission_tables/main_results.{csv,tex}` and `ablation_results.{csv,tex}`. Main CSV probabilities are fractions; LaTeX main-table probabilities are percentages. Ablation PMD fields are percentages.

## Check before handing in

- Review the exact PDF and contribution/AI statements; no new claims or experiments were introduced by repository cleanup.
- Run model smoke checks in a CPU PyTorch environment; the cleanup's automated check is saved-evidence table generation, not fresh model evaluation.
- Supply authentic earlier code history for all three members and the actual accessed baseline commit if recoverable. Snapshot imports do not establish either.
- Retain the instructor's custom-project and AI-use permissions applicable to the submitted work.
- Confirm presentation/demo inclusion. They are not marked complete by the repository cleanup.
- Tag the final reviewed commit as `v1.0-final` if required by the course. No release/tag is claimed unless it exists remotely.

The paper and source ZIP were compiled and visually checked when uploaded. The build script compiles the maintained source; old evidence/report generators should not be used to overwrite it.
