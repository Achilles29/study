"""Explicit new mathematics cases; prose is authored per task, not name/number templates."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal
import json,math
HERE=Path(__file__).resolve().parent
CASES={};CERTS=[]
def render(v,decimal=False):
 v=F(v)
 if v.denominator==1:return str(v.numerator)
 if decimal:
  d=v.denominator
  while d%2==0:d//=2
  while d%5==0:d//=5
  assert d==1
  return format(Decimal(v.numerator)/Decimal(v.denominator),'f').rstrip('0').rstrip('.').replace('.',',')
 return f'{v.numerator}/{v.denominator}'
def N(prompt,v,why,unit='',wrong=None,decimal=False):
 v=F(v)
 if wrong is None:
  step=F(1,10)if v.denominator!=1 else F(1)
  wrong=[]
  for a in[v+step,v-step,2*v,v+2*step,v+3*step]:
   if a>=0 and a!=v and a not in wrong:wrong.append(a)
   if len(wrong)==3:break
 assert len(wrong)==3 and len(set([v]+list(map(F,wrong))))==4
 return {'prompt':prompt,'answer':render(v,decimal)+unit,'wrong':[render(x,decimal)+unit for x in wrong],'explanation':why,'numeric':{'value':str(v),'unit':unit,'decimal':decimal}}
def Q(prompt,ans,wrong,why):return {'prompt':prompt,'answer':ans,'wrong':wrong,'explanation':why}
def C(n,context,items):
 assert len(items)==5
 CASES.setdefault(n,[]).append((context,items))
def write():
 from package import destination
 assert not any((destination('matematika',n)/'import-receipt.json').exists()for n in CASES),'Published math frozen'
 for n,cases in CASES.items():
  assert len(cases)==8,(n,len(cases))
  lines=[]
  for case,(context,items)in enumerate(cases,1):
   lines.append('@ '+context)
   for offset,q in enumerate(items,1):
    assert len({q['answer'],*q['wrong']})==4
    lines.append('|'.join(['h',q['prompt'],q['answer'],*q['wrong'],q['explanation']]))
    if'numeric'in q:CERTS.append({'material':n,'case':case,'offset':offset,**q['numeric']})
  (HERE/f'matematika-{n:02}.txt').write_text('\n'.join(lines)+'\n')
 (HERE/'MATH-AUTHOR-CERTIFICATES.json').write_text(json.dumps(CERTS,ensure_ascii=False,indent=2)+'\n')
