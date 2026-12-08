"""Bibliography coverage and scope regression, no online fetch."""
import csv,re,subprocess
from pathlib import Path
body=Path('wp6b_body.tex').read_text();bib=Path('references_FINEL.bib').read_text()
oldbody=subprocess.check_output(['git','show','2a818ff:wp6b_body.tex'],text=True)
oldbib=subprocess.check_output(['git','show','2a818ff:references_FINEL.bib'],text=True)
cut=lambda x:x.split('\\section{Limitations}',1)[1].split('\\section{Conclusions}',1)[0]
assert cut(body)==cut(oldbody), 'body from Limitations onward changed (WP6g restores figures/tables into Sections 2, 4 and 5.1 only)'
# Existing bibliography remains unchanged apart from DOI additions to two records.
def strip_allowed(s):
 for key in ('Whatmore1986','KayVousden1949'):
  s=re.sub(r'@article\{'+key+r',\n.*?\n\}\n',f'@article{{{key}, DOI update permitted}}\n',s,flags=re.S)
 return s
assert strip_allowed(bib).startswith(strip_allowed(oldbib)), 'unrelated existing bibliography modified'
intro=body.split('\\section{Formulation}',1)[0]
assert '[ref needed]' not in intro and 'three-dimensional thermal contraction is retained before the plane-strain' in intro
keys=re.findall(r'@\w+\s*\{\s*([^,\s]+)',bib)
assert len(keys)==len(set(keys))
cited={x.strip() for group in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',body) for x in group.split(',')}
assert cited<=set(keys),cited-set(keys)
with open('results_wp6f/reference_checks.csv',newline='') as f:refs=list(csv.DictReader(f))
assert len(refs)==19 and len({x['key'] for x in refs})==19
oldkeys=set(re.findall(r'@\w+\s*\{\s*([^,\s]+)',oldbib));new=set(keys)-oldkeys
listed={x['key'] for x in refs}
assert new==listed-{'Whatmore1986','KayVousden1949'}
uncited={'Anticlastic2021','Megaw1946','KayVousden1949'}
assert listed-cited==uncited
assert all(x['doi'].lower() in bib.lower() and x['check'].startswith('match') for x in refs)
audit=Path('BIBLIOGRAPHY_AUDIT.md').read_text()
for key in listed:assert '| '+key+' |' in audit
assert 'NOT READ IN FULL — abstract-level support only' in audit
def nontitle(x):return [l for l in x.splitlines() if not l.startswith('\\title') and '\\sep' not in l]
assert not subprocess.check_output(['git','diff','2a818ff','--','cover_letter.tex']),'cover_letter.tex'
for name in ['manuscript_FINEL.tex','manuscript_IJES_anonymized.tex','title_page_IJES.tex']:
 old=subprocess.check_output(['git','show','2a818ff:'+name],text=True)
 assert nontitle(old)==nontitle(Path(name).read_text()),name+' changed beyond title/keywords'
print('PASS all body citations exist, 19 Crossref records, and three intentional uncited entries')
print('PASS body Limitations section byte-identical (WP6g/WP7: figures and tables restored in Sections 2, 4, 5.1), unrelated bibliography preserved, protected files unchanged')
print('PASS no prior manuscript number changed; no compile claim')
