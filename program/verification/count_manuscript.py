"""Approximate prose words and LaTeX numbered display/figure/table counts."""
import re
from pathlib import Path
s=Path('wp6b_body.tex').read_text()
s=re.sub(r'(?<!\\)%[^\n]*','',s)
equations=0
for env,content in re.findall(r'\\begin\{(equation\*?|align\*?)\}(.*?)\\end\{\1\}',s,re.S):
 if env.endswith('*'):continue
 equations+=1 if env=='equation' else len(re.split(r'(?<!\\)\\\\',content))-len(re.findall(r'\\(?:notag|nonumber)\b',content))
prose=re.sub(r'\\begin\{(equation\*?|align\*?)\}.*?\\end\{\1\}',' ',s,flags=re.S)
prose=re.sub(r'\$.*?\$',' ',prose,flags=re.S)
prose=re.sub(r'\\(?:includegraphics|label|ref|eqref|appref|cite)(?:\[[^]]*\])?\{[^}]*\}',' ',prose)
prose=re.sub(r'\\[A-Za-z]+',' ',prose)
words=len(re.findall(r"\b[A-Za-z]+(?:[-'][A-Za-z]+)*\b",prose))
results=s.split('\\section{Results and discussion}',1)[1].split('\\section{Limitations}',1)[0]
print('Approximate prose words:',words)
print('Numbered display equations (including align rows):',equations)
print('Figures:',len(re.findall(r'\\begin\{figure\}',s)))
print('Tables:',len(re.findall(r'\\begin\{table\}',s)))
print('Results subsections:',len(re.findall(r'\\subsection\{',results)))
