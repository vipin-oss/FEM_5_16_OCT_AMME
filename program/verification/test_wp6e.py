"""No-FE-solve checks for source transcription and protected scope."""
import csv,re,subprocess
from pathlib import Path
with open('results_wp6a/secondary_diagnostic.csv',newline='') as f:r=list(csv.DictReader(f))
assert all(None not in x and all(v is not None for v in x.values()) for x in r)
for key,value in [('p1',-341),('p2',72),('total',-269)]:
 x=next(x for x in r if x['quantity']==key);assert float(x['value'])==value
 assert x['source']=='Eklund and Karttunen SI Table S3, verified from the SI PDF'
d=list(csv.DictReader(open('results_wp6c/zgonik_table_III_inputs.csv',newline='')))
for name,kind,v,accuracy,source in [('d31','fitted',-33.4,'',''),('d31','measured',-32.5,'2','Table III'),('d33','fitted',90,'',''),('d33','measured',90,'5','text/Table I')]:
 x=next(x for x in d if x['parameter']==name and x['kind']==kind)
 assert float(x['value'])==v and x['accuracy']==accuracy and x['accuracy_source']==source
ledger=Path('CLAIM_LEDGER.md').read_text()
for t,p1,p2,total in [(200,-347,62,-284),(250,-357,68,-289),(300,-341,72,-269),(350,-324,76,-249),(400,-316,78,-238)]:
 assert re.search(rf'\| {t} \| {p1} \| \+{p2} \| {total} \|',ledger)
assert 'No universal reversal claim; no experimental validation; no manuscript changes.' not in ledger
body=Path('wp6b_body.tex').read_text()
assert 'near 413 K' in body and '396 K' in body and '95 wt\\% BaTiO' in body and '5 wt\\% CaTiO' in body
assert 'Adkins' not in body
for path in ['manuscript_FINEL.tex','manuscript_IJES_anonymized.tex','cover_letter.tex','title_page_IJES.tex']:
 assert not subprocess.check_output(['git','diff','HEAD','--',path]),path
# Only the specifically authorized screening-range sentences may change.
old=subprocess.check_output(['git','show','HEAD:abstract.tex'],text=True)
old=old.replace('stiffening of the dielectric constant. The ratio remains between 0.42 and 0.54\nover the sampled restraint, finite-width, span and $e_{31}$, $e_{33}$ variations.', 'stiffening of the dielectric constant. Across the sampled restraint,\nfinite-width, span and piezoelectric variations, including the joint\nrestraint--piezoelectric sweeps, the screening ratio ranges from 0.3992 to\n0.5373; this range is not a general bound.')
assert Path('abstract.tex').read_text()==old
old=subprocess.check_output(['git','show','HEAD:highlight.tex'],text=True).replace('ratio 0.42--0.54 over sampled cases','ratio 0.3992--0.5373 over sampled cases')
assert Path('highlight.tex').read_text()==old
print('PASS source records, SI row transcriptions, measured/fitted distinctions, and protected files; no FE solve')
