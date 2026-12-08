"""Cross-check WP8 summary language and documented limitations."""
import csv,re
from pathlib import Path
abstract=Path('abstract.tex').read_text();high=Path('highlight.tex').read_text();body=Path('wp6b_body.tex').read_text()
intro=body.split(r'\section{Introduction}',1)[1].split(r'\section{Formulation}',1)[0]
concl=body.split(r'\section{Conclusions}',1)[1].split(r'\section{Future scope}',1)[0]
for text in (abstract,intro,concl):
 assert 'clamp' in text and 'energy' in text and ('polarity' in text or 'sign' in text)
for text in (abstract,high,concl): assert 'sampled' in text
assert 'not been performed' in abstract and 'experimental validation' in concl
assert 'interpolated' in concl and 'third full lateral' in concl
r=list(csv.DictReader(open('results_wp8/screening_range.csv')));lo,hi=(f"{float(x['value']):.4f}" for x in r)
assert re.search(r'ranges from '+lo+r' to\s+'+hi,abstract)
assert f'ratio {lo}--{hi} over sampled cases' in high
phase=list(csv.DictReader(open('results_wp8/alpha_e31_phase.csv')))
width=list(csv.DictReader(open('results_wp8/width_5_20.csv')))
assert all(float(r['V_A_V'])<0 for r in phase+width)
print('PASS WP8 summary, sampled range, Case A signs and validation limitations')
