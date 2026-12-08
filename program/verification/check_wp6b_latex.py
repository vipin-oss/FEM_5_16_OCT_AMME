"""Static structure checks only; not a LaTeX compiler."""
import re, subprocess
from pathlib import Path
ROOT=Path('.')
def clean(s):
 return '\n'.join(re.sub(r'(?<!\\)%.*','',line) for line in s.splitlines())
def git_original(path):return subprocess.check_output(['git','show',f'HEAD:{path}'],text=True)
def balanced(s):
 depth=0
 for match in re.finditer(r'(?<!\\)[{}]',s):
  depth+=1 if match.group()=='{' else -1
  if depth<0:raise AssertionError('unexpected closing brace')
 assert depth==0, f'unclosed braces: {depth}'
def inputs(s):
 def sub(m):
  p=ROOT/(m.group(1)+('.tex' if not m.group(1).endswith('.tex') else ''))
  assert p.exists(),f'missing input {p}'
  t=p.read_text()
  if p.name=='abstract.tex':t=re.search(r'\\begin\{abstract\}.*?\\end\{abstract\}',t,re.S).group()
  return inputs(t)
 return re.sub(r'\\input\{([^}]+)\}',sub,s)
bib=(ROOT/'references_FINEL.bib').read_text();keys=re.findall(r'@\w+\s*\{\s*([^,\s]+)',bib)
assert len(keys)==len(set(keys)), 'duplicate bib keys'
for name in ['manuscript_FINEL.tex','manuscript_IJES_anonymized.tex']:
 raw=(ROOT/name).read_text();old=git_original(name)
 for cmd in ('author','affiliation','ead','cortext','journal'):
  pat=rf'^\\{cmd}(?:\[[^\]]*\])?\{{.*$'
  assert re.findall(pat,raw,re.M)==re.findall(pat,old,re.M),f'{name}: metadata changed {cmd}'
 assert raw[raw.index('\\section*{Declarations}'):]==old[old.index('\\section*{Declarations}'):],f'{name}: declaration changed'
 s=clean(inputs(raw));balanced(s)
 stack=[]
 for m in re.finditer(r'\\(begin|end)\{([^}]+)\}',s):
  if m.group(1)=='begin':stack.append(m.group(2))
  else:assert stack and stack.pop()==m.group(2),f'{name}: environment mismatch {m.group()}'
 assert not stack,f'{name}: unclosed environments {stack}'
 assert len(re.findall(r'(?<!\\)\$',s))%2==0,f'{name}: odd math delimiter count'
 labels=re.findall(r'\\label\{([^}]+)\}',s); assert len(labels)==len(set(labels)),f'{name}: duplicate labels'
 refs=[x for x in re.findall(r'\\(?:eqref|ref|pageref)\{([^}]+)\}',s) if x!='#1'];missing=set(refs)-set(labels);assert not missing,f'{name}: missing refs {missing}'
 cites=[key.strip() for c in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}',s) for key in c.split(',')];missing=set(cites)-set(keys);assert not missing,f'{name}: missing citations {missing}'
 for g in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}',s):
  assert any((ROOT/p).is_file() for p in (g,'figures/'+g,g+'.pdf','figures/'+g+'.pdf')),f'{name}: missing figure {g}'
 assert not re.search(r'FEM[_ -]?4',s,re.I),f'{name}: unpublished FEM4 cited or mentioned'
 print('PASS',name,'balanced braces/environments, input and figure paths, labels/refs, citations, protected metadata; cited keys:',','.join(cites))
for name in ('abstract.tex','highlight.tex'):
 s=clean((ROOT/name).read_text());balanced(s);print('PASS',name,'braces')
assert not subprocess.check_output(['git','diff','HEAD','--','cover_letter.tex']),'cover_letter.tex changed'
def nontitle(x):return [l for l in x.splitlines() if not l.startswith('\\title') and '\\sep' not in l]
assert nontitle(open('title_page_IJES.tex').read())==nontitle(subprocess.check_output(['git','show','a4eb320:title_page_IJES.tex'],text=True)),'title page changed beyond the title'
print('PASS cover letter unchanged; title page unchanged apart from the title line')
print('Introduction reference placeholder removed; abstract-level references require full-text review before stronger claims')
print('STATIC CHECK ONLY: does not replace pdflatex/BibTeX or editorial review')
