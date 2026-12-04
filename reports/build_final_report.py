"""Compile the maintained manuscript and package its editable Overleaf sources.

Run from the repository root: python reports/build_final_report.py
Requires a TeX distribution with IEEEtran, PGFPlots, BibTeX and pdfLaTeX.
The manuscript text and bibliography are never regenerated or overwritten.
"""
from pathlib import Path
import shutil
import subprocess
import zipfile

folder = Path(__file__).resolve().parent / 'final'
sources = ['final_report.tex', 'refs.bib', 'README.md']
for name in sources:
    if not (folder / name).is_file():
        raise FileNotFoundError(folder / name)

if shutil.which('latexmk'):
    subprocess.run(['latexmk', '-pdf', '-halt-on-error', '-interaction=nonstopmode',
                    'final_report.tex'], cwd=folder, check=True)
else:
    for command in (
        ['pdflatex', '-halt-on-error', '-interaction=nonstopmode', 'final_report.tex'],
        ['bibtex', 'final_report'],
        ['pdflatex', '-halt-on-error', '-interaction=nonstopmode', 'final_report.tex'],
        ['pdflatex', '-halt-on-error', '-interaction=nonstopmode', 'final_report.tex'],
    ):
        subprocess.run(command, cwd=folder, check=True)

with zipfile.ZipFile(folder / 'final_report_source.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for name in sources:
        z.write(folder / name, name)
print(folder / 'final_report.pdf')
print(folder / 'final_report_source.zip')
