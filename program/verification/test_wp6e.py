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
# Permit the explicitly synchronized WP8 overview and aggregate range change.
rr=list(csv.DictReader(open('results_wp8/screening_range.csv')))
lo=f"{float(rr[0]['value']):.4f}";hi=f"{float(rr[1]['value']):.4f}"
old=subprocess.check_output(['git','show','HEAD:abstract.tex'],text=True)
old=old.replace('finite-width, span and piezoelectric variations, including the joint', 'finite-width, span and material variations, including the joint')
old=re.sub(r'(the screening ratio ranges from )\d+\.\d+( to\s+)\d+\.\d+',lambda m:m.group(1)+lo+m.group(2)+hi,old)
added='A plane-strain polarity map and finite-width comparisons distinguish the\nsecondary diagnostic from the total voltage. Field-decay widths depend on the\nmesh and clamp, and discrete charge and energy balances are checked.\n'
assert Path('abstract.tex').read_text().replace(added,'')==old.replace(added,'')
old=subprocess.check_output(['git','show','HEAD:highlight.tex'],text=True)
old=re.sub(r'(ratio )\d+\.\d+--\d+\.\d+( over sampled cases)',lambda m:m.group(1)+lo+'--'+hi+m.group(2),old)
added='\\item Field-decay widths depend on the mesh and clamp; charge and energy balances are checked.\n'
assert Path('highlight.tex').read_text().replace(added,'')==old.replace(added,'')
print('PASS source records, SI row transcriptions, measured/fitted distinctions, and protected files; no FE solve')
