"""Explicitly scoped Grade5 authoring helpers; no automatic correction of Indonesian text."""
from pathlib import Path
from fractions import Fraction
from itertools import permutations,combinations,product
import math,json,hashlib,inspect
from decimal import Decimal
from package import export,ROOT
HERE=Path(__file__).resolve().parent
def dec(x):
 x=Fraction(x);d=x.denominator
 while d%2==0:d//=2
 while d%5==0:d//=5
 assert d==1,('nonterminating decimal',x)
 return format(Decimal(x.numerator)/Decimal(x.denominator),'f').rstrip('0').rstrip('.').replace('.',',')if x.denominator!=1 else str(x.numerator)
def fmt(x):
 if isinstance(x,Fraction):return fmt(x.numerator)if x.denominator==1 else f'{x.numerator}/{x.denominator}'
 if isinstance(x,int):return f'{x:,}'.replace(',','.')
 return str(x)
def mixed(x):
 x=Fraction(x)
 if x.denominator==1:return fmt(x.numerator)
 whole,remainder=divmod(x.numerator,x.denominator)
 return (fmt(whole)+' 'if whole else'')+f'{remainder}/{x.denominator}'
class Material:
 def __init__(self,subject,n):
  self.subject=subject;self.n=n;self.items=[]
  self.authoring_file=str(Path(inspect.currentframe().f_back.f_globals['__file__']).resolve().relative_to(ROOT))
 def add(self,level,skill,prompt,answer,wrong,why,proof=None):
  assert len(wrong)==3 and len(set([str(answer)]+list(map(str,wrong))))==4,(prompt,answer,wrong)
  self.items.append({'difficulty':level,'prompt':prompt,'answer':str(answer),'wrong':list(map(str,wrong)),
   'explanation':why,'source':{'kind':'baru','authoring_file':self.authoring_file,
   'subject':self.subject,'grade':'sd_5','material':self.n,'skill':skill,'proof':proof}})
 def number(self,level,skill,prompt,value,why,proof,unit='',offsets=(1,2,-1),decimal=False):
  values=[value];delta=1
  for offset in offsets:
   candidate=value+offset
   if candidate not in values and candidate>=0:values.append(candidate)
  while len(values)<4:
   candidate=value+delta;delta+=1
   if candidate not in values:values.append(candidate)
  render=dec if decimal else mixed if unit=='%'else fmt
  self.add(level,skill,prompt,render(value)+unit,[render(x)+unit for x in values[1:]],why,{'expression':proof,'expected':str(value),'unit':unit,'format':'decimal'if decimal else'percent'if unit=='%'else'default'})
 def save(self):
  from assets import decorate
  decorate(self)
  folder=export(self.subject,self.n,self.items,['Setiap soal dipetakan ke materi kelas 5/Fase C; soal hitungan memiliki model pemeriksa terpisah.','Paket baru; tidak memakai pengayaan lintas mapel sebagai pengganti kompetensi inti.'])
  (folder/'AUTHORING.json').write_text(json.dumps(self.items,ensure_ascii=False,indent=2)+'\n')
  return folder
