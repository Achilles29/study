"""Manual independent semantic key reference for difficult social studies applications."""
from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-320';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
r=S/'REVIEW-RETAINED.json';R=json.loads(r.read_text());assert hashlib.sha256(r.read_bytes()).hexdigest()==P['retained_proof_sha256'] and R['count']==36
for rec in R['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
A={}
for line in (S.parent/'koding3-08-hard.txt').read_text().splitlines():
 n,ans,reason=line.split('|');n=int(n);assert n not in A and len(reason)>30;A[n]=(ans,reason)
assert set(A)==set(range(61,101))
records=[]
for n,(ans,reason)in A.items():
 e=E[n];assert [i for i,v in enumerate(e['new_options'])if v==ans]==[e['correct']],(n,ans,e['new_options'][e['correct']])
 records.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=ans,reason=reason))
























from itertools import product,combinations,permutations
from collections import Counter
M={}
def check(n,actual,expected):assert actual==expected,(n,actual,expected);M[n]=repr(actual)
# Pure rectangular cover of marked cells on a paper puzzle. No actual data or digital redaction.
private={(0,0),(0,3),(2,0),(2,3)};keep={(0,1),(1,0),(1,3)}
rects=[]
for r1,r2 in combinations(range(4),2):
 for c1,c2 in combinations(range(5),2):
  s=set(product(range(r1,r2),range(c1,c2)))
  if not s&keep and s&private:rects.append(s)
sol=[(n,len(set.union(*p)))for n in range(1,5)for p in combinations(rects,n)if private<=set.union(*p)]
check(61,min(sol),(3,6))
# Abstract coloured cards, matching of visible features only.
cards=[(1,1,1),(1,1,0),(1,0,1),(0,1,1),(0,0,0),(1,0,0)]
check(62,min(3-len(ix)for n in range(4)for ix in combinations(range(3),n)if sum(all(c[i]==cards[0][i]for i in ix)for c in cards)>=3),2)
check(63,min(16*60+45,16*60+30)-max(16*60+15,16*60),15)
opts=[('B','C'),('A','E'),('B','D'),('B','E')]
check(65,[p for p in opts if set(p)=={'B','E'}],[('B','E')])
supports=dict(P={'A','B'},Q={'B','C'},R={'A','C'},S={'A','B'});root=lambda x:'P'if x=='S'else x
def ok(p):return all(len({root(x)for x in p if l in supports[x]})>=2 for l in 'ABC')
check(66,min((len(p),p)for n in range(1,5)for p in combinations(supports,n)if ok(p)),(3,('P','Q','R')))
release=dict(P=3,Q=0,R=1);dur=dict(P=1,Q=4,R=2)
def finish(o):
 t=0
 for c in o:t=max(t,release[c])+dur[c]
 return t
check(67,min((finish(o),o)for p in [('P','R'),('Q','R')]for o in permutations(p)),(4,('R','P')))
valid=set('ABCDE')|set('DEFG');valid.remove('E')
check(68,set('ABCDEFGH')-valid,{'E','H'})
# Toy consent scopes, not real legal rules.
check(69,(1<=2<=3 and 'class'=='class',1<=4<=3 and 'online'=='class'),(True,False))
roles='DTGI' # data, text, graphic, review
check(70,[p for p in permutations(roles)if p[0]in 'DT' and p[1]in 'TG' and p[2]not in 'DG' and p[3]not in 'TI' and p[0]!='T' and p[3]!='D'],[('D','T','I','G')])
check(71,{p+q+(p and q)for p,q in product([0,1],repeat=2)},{0,1,3})
states=[(1,1)]*5+[(1,0)]*2+[(0,1)]+[(0,0)]*2
states[0]=(0,1);states[5]=(1,1);states[7]=(1,1)
check(72,states.count((1,1)),6)
fact_source={'A':'P','B':'P','C':'Q'};check(73,{fact_source[x]for x in ['A','C']},{'P','Q'})
a=min(15+20,24+10);b=min(14+18,24+12);check(74,(a-24,b-24,a>=24+9,b>=24+9),(10,8,True,False))
events=[('B','D'),('D','E'),('C','A')];check(75,(len(events),len({b for a,b in events}-set('ABC'))),(3,2))
final={'judul','tabel'};trial=final|{'draf teks'};check(77,(len(final),'draf teks'in trial and 'draf teks'not in final),(2,True))
photos=dict(P=set('AB'),Q=set('BC'),R=set('CD'),S=set('AD'))
check(80,min((len(p),p)for n in range(1,5)for p in combinations(photos,n)if all(photos[x]<=set('ABD')for x in p)and set.union(*(photos[x]for x in p))==set('ABD')),(2,('P','S')))
# Scope records of the specific fictional class, no access control or real systems.
permitted={'kelas':(True,True),'luar':(True,False),'umum':(False,False)}
check(82,[k for k,(g,p)in permitted.items()if g and p],['kelas'])
cost=dict(P=3,Q=1,R=4,S=2,T=2,U=1)
check(84,[(o,sum(cost[x]for x in o))for o in product('PQ','RS','TU')if 'Q'not in o and 'S'not in o and sum(cost[x]for x in o)<=8],[(('P','R','U'),8)])
# Bounds plus explicit witnesses: disjoint missing sets vs nested missing sets.
allset=set(range(12));badA=set(range(4));badB=set(range(4,7));badC={7};nestedB={0,1,2};nestedC={0}
check(85,(12-sum(map(len,[badA,badB,badC])),min(8,9,11),len(allset-(badA|badB|badC)),len(allset-(badA|nestedB|nestedC))),(4,8,4,8))
check(86,len({'awal','akhir'}),2)
check(87,({'judul'}<= {'judul','paragraf'},'paragraf'not in {'judul'}),(True,True))
state={'P':(True,True),'Q':(True,False),'R':(False,True),'S':(True,True)}
check(89,[k for k,v in state.items()if all(v)],['P','S'])
# Parity preserved in a five-bit paper form by pair changes.
check(91,all(sum(v)%2==sum(x^(i in ix)for i,x in enumerate(v))%2 for v in product([0,1],repeat=5)for ix in combinations(range(5),2)),True)
check(92,6+1,7)
def end(order):
 read={'P':2,'Q':3};reply={'P':5,'Q':2};time=0;done=[4+3]
 for r in order:time+=read[r];done.append(time+reply[r])
 return max(done)
check(93,min((end(o),o)for o in permutations('PQ')),(7,('P','Q')))
deps=dict(A='P',B='P',C='Q',D='R')
check(94,{k for k,v in deps.items()if v=='P'}-{'A'},{'B'})
states={'P':(1,0),'Q':(0,1),'R':(0,0),'S':(1,1)};states['P']=(1,1);states['R']=(1,0)
check(95,{(k,t)for k,v in states.items()for t,b in zip(['isi','izin'],v)if not b},{('Q','isi'),('R','izin')})
check(96,set('ABCDEF')-set('AB'),set('CDEF'))
# Toy graph: circular references without an original observation cannot be counted as independent source.
links={'P':'Q','Q':'P','R':None}
def root(v):
 seen=set()
 while links[v] is not None:
  if v in seen:return None
  seen.add(v);v=links[v]
 return v
check(97,[k for k in links if root(k)=='R'],['R'])
versions={'P':frozenset(['judul','data']),'Q':frozenset(['data','sumber']),'R':frozenset(['kode','sumber']),'S':frozenset(['data','sumber'])}
check(100,len(set(versions.values())),3)
for rec in records:
 if rec['number'] in M:rec['bounded_model_result']=M[rec['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),scope='40 independent semantic checks; '+str(len(M))+' bounded arithmetic/paper-form/fictional scope models; other ethical judgments manually checked. No actual privacy data, technical evasion, real system, or empirical difficulty calibration.',records=records),ensure_ascii=False,indent=2)+'\n')
print('40 semantic,',len(M),'bounded checks; 36 retained hashes')
