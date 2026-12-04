# CISC 867 final report

Edit `final_report.tex` and `refs.bib`. The manuscript embeds the figure data
and draws its figures with TikZ and PGFPlots.

## Compile the manuscript

On Overleaf, upload `final_report_source.zip`, set `final_report.tex` as the
main document, and select pdfLaTeX. From an extracted source archive, run
`latexmk -pdf final_report.tex` with a TeX distribution that includes IEEEtran,
BibTeX and PGFPlots.

From the repository root, the following command builds the PDF and Overleaf
archive in `reports/final/` from the edited sources.

```sh
python reports/build_final_report.py
```

## Check the results

Run `python reports/make_submission_tables.py` from the repository root to
regenerate the main comparison and acquisition ablation from the saved results.
The CSV and LaTeX tables are written to `reports/submission_tables/`.

The earlier evidence draft can be reconstructed in a separate directory with
`python reports/rebuild_evidence_draft.py OUTPUT`.
