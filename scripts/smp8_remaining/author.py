from core import *
from fractions import Fraction as F
from collections import Counter
import re
BANK={s:{str(n):[]for n in range(1,9)}for s in SUBJECTS}
def add(s,n,level,design,prompt,answer,wrong,why,cert=None):
 assert level in ['mudah','sedang','sulit']
 assert len(set([str(answer),*map(str,wrong)]))==4,(s,n,design,answer,wrong)
 assert len(why)>25
 BANK[s][str(n)].append(dict(difficulty=level,prompt=prompt,answer=str(answer),wrong=list(map(str,wrong)),explanation=why,source=dict(kind='baru',subject=s,grade='smp_8',material=n,design=design,variant=1),certificate=cert))
def rows(s,n,level,design,data):
 for i,line in enumerate(data.strip().splitlines(),1):
  parts=line.split('|');assert len(parts)==6,(design,i,len(parts))
  p,a,b,c,d,w=parts;add(s,n,level,f'{design}-{i:02}',p,a,[b,c,d],w)
def case(s,n,level,design,context,data):
 for i,line in enumerate(data.strip().splitlines(),1):
  p,a,b,c,d,w=line.split('|');add(s,n,level,f'{design}-{i:02}',context+'\n\n'+p,a,[b,c,d],w)
def number(s,n,level,design,p,value,wrong,why,cert):add(s,n,level,design,p,str(value),list(map(str,wrong)),why,cert)
def finish(file):
 assert not any((destination(s,1)/'import-receipt.json').exists()for s in SUBJECTS),'Published authoring is frozen'
 for mats in BANK.values():
  for items in mats.values():
   for q in items:
    match=re.fullmatch(r'(.+)-(\d+)',q['source']['design'])
    if match:q['source'].update(case_family=match[1],variant=int(match[2])+1)
    q['source'].update(authoring_file=str(Path(file).resolve().relative_to(ROOT)),authoring_file_sha256=digest(Path(file)))
 name=Path(file).stem.upper()+'-NEW.json';save(HERE/name,BANK)
 print(name,sum(len(a)for m in BANK.values()for a in m.values()))
