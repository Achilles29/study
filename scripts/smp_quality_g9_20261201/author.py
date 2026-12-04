from core import *
from fractions import Fraction as F
BANK={str(g):{s:{str(n):[]for n in range(1,9)}for s in SUBJECTS}for g in [8,9]}
def add(g,s,n,l,d,p,a,w,why,cert=None):
 a=str(a);w=list(dict.fromkeys(str(x)for x in w if str(x)!=a));assert len(w)>=3,(g,s,n,d,a,w)
 BANK[str(g)][s][str(n)].append(dict(difficulty=l,prompt=p.strip(),answer=a,wrong=w[:3],explanation=why.strip(),certificate=cert,source=dict(kind='new_reviewed',grade=f'smp_{g}',subject=s,material=n,design=d,variant=1)))
def calc(g,n,l,d,p,v,why,cert,prob=False):
 v=F(v);w=[v+i for i in[1,-1,2,-2,3]]
 if prob:w=[x for x in [F(0),F(1),F(1,2),F(1,3),F(2,3),v/2,(v+1)/2]if 0<=x<=1]
 add(g,'matematika',n,l,d,p,v,w,why,cert)
def row(g,s,n,l,d,text):
 pending=[];i=0
 for line in text.strip().splitlines():
  pending.append(line)
  if line.count('|')!=5:continue
  p,a,b,c,e,why='\n'.join(pending).split('|');pending=[];i+=1;add(g,s,n,l,f'{d}-{i}',p,a,[b,c,e],why)
 assert not pending,(d,pending)
def case(g,s,n,l,d,text,qs):
 for i,line in enumerate(qs.strip().splitlines()):
  p,a,b,c,e,why=line.split('|');add(g,s,n,l,f'{d}-{i+1}',text+'\n\n'+p,a,[b,c,e],why)
def finish(file):
 assert not(HERE/'PUBLISHED.json').exists(),'Authoring frozen'
 for grades in BANK.values():
  for mats in grades.values():
   for items in mats.values():
    for q in items:q['source'].update(authoring_file=str(Path(file).resolve().relative_to(ROOT)),authoring_file_sha256=digest(Path(file)))
 save(HERE/(Path(file).stem.upper()+'-NEW.json'),BANK);print('New candidates',sum(len(a)for g in BANK.values()for m in g.values()for a in m.values()))
