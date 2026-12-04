"""Regenerate final-paper Tables I and V from saved CSV evidence; no training.

Usage: python reports/make_submission_tables.py [--cohort PATH]
Python standard library only; saved Windows paths work on every platform.
"""
from pathlib import Path
import argparse
import csv
import json
import math
import statistics

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--cohort', type=Path, default=root/'final-report-work/methods/results/course_completion_20261109-133839')
args = parser.parse_args()
out = root/'reports/submission_tables'
out.mkdir(parents=True, exist_ok=True)
results = root/'final-report-work/methods/results'
rows = list(csv.DictReader((args.cohort/'independent_evaluation.csv').open()))
records = {r['source'].replace('\\', '/').rsplit('/', 1)[-1]: r
           for r in rows if r['stage'] == 'stage1_validated'}
main, main_rows = [], []
main += [r'\begin{table*}[t]\centering\small',
    r'\caption{Independent test at sensing SNR 15 dB and communication SNR 20 dB. Each receiver uses its validation-selected beam. PMD, PFA, and SER are percentages. PMD intervals are 95\% test-frame Wilson intervals. RMSE uses detected targets.}\label{tab:main-final}',
    r'\begin{tabular}{lrrrrr}\toprule',
    r'Model & PMD & 95\% CI & PFA & SER & RMSE (m)\\\midrule']
for label, name in [('Nominal array','nominal_reference.npz'),('Known array','known_reference.npz'),
                    ('SL archive','SL_85000.npz'),('UL archive','UL_85000.npz'),('SSL archive','SSL_SL_UL_1000.npz')]:
    r = records[name]
    if r['status'] != 'ok':
        raise ValueError(f'{name}: {r["status"]}; no successful test result')
    lo, hi = json.loads(r['pmd_ci95'])
    m = {k:float(r[k]) for k in ('pmd','pfa','ser','rmse_detected')}
    main_rows.append(dict(model=label, **m, pmd_lower=lo, pmd_upper=hi))
    main.append(f"{label} & {100*m['pmd']:.2f} & [{100*lo:.2f},{100*hi:.2f}] & {100*m['pfa']:.2f} & {100*m['ser']:.3f} & {m['rmse_detected']:.3f}"+r'\\')
main += [r'\bottomrule\end{tabular}',r'\end{table*}']
(out/'main_results.tex').write_text('\n'.join(main)+'\n')

calibration = {r['rule']:r for r in csv.DictReader((results/'summary_th10_cpu/summary.csv').open())}
mean_key = next(k for k in calibration['weak'] if k.startswith('final calib err') and k.endswith('mean'))
ci_key = next(k for k in calibration['weak'] if k.startswith('final calib err') and k.endswith('ci95'))
ablation = [r'\begin{table}[t]\centering\small',
    r'\caption{One-component ablations under the independent joint test. All variants receive 2,200 updates. Means and 95\% Student-$t$ half-widths use five optimization seeds.}\label{tab:ablation-final}',
    r'\begin{tabular}{lrrr}\toprule', r'Variant & Labels & $e_d$ & PMD (\%)\\\midrule']
ablation_rows = []
for rule, label, count in [('trace','Full trace',60),('weak_noRC','No batch update',60),
                            ('fixed','Fixed initial labels',10),('weak','Proposed method',60)]:
    values=[]
    for seed in range(5):
        matches=[r for n,r in records.items() if n.startswith(f'active_{rule}_s{seed}_th10_cpu_20261108-')]
        if len(matches)!=1 or matches[0]['status']!='ok':
            raise ValueError(f'Expected one successful independent result for {rule}, seed {seed}')
        values.append(100*float(matches[0]['pmd']))
    pm=statistics.mean(values); ph=2.7764451051977987*statistics.stdev(values)/math.sqrt(5)
    cm=float(calibration[rule][mean_key]); ch=float(calibration[rule][ci_key])
    ablation_rows.append(dict(rule=rule,change=label,labels=count,calibration_mean=cm,
        calibration_ci_halfwidth=ch,pmd_percent_mean=pm,pmd_percent_ci_halfwidth=ph))
    ablation.append(f'{label} & {count} & ${cm:.4f}\\pm{ch:.4f}$ & ${pm:.3f}\\pm{ph:.3f}$'+r'\\')
ablation += [r'\bottomrule\end{tabular}',r'\end{table}']
(out/'ablation_results.tex').write_text('\n'.join(ablation)+'\n')
for name, data in [('main_results',main_rows),('ablation_results',ablation_rows)]:
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
print(f'Generated Table I (5 models) and Table V (4 ablations) in {out}')
