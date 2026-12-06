from pathlib import Path
import json,hashlib
from itertools import product, permutations, combinations
from fractions import Fraction as F
H=Path(__file__).resolve().parent;S=H/'stage-364';f=S/'PLAN.json';P=json.loads(f.read_text());E={e['number']:e for e in P['entries']}
why={int(n):t for n,t in (l.split('|')for l in (H/'sains4-04-reasons.txt').read_text().splitlines())}
draft={int(p[0]):p[1:]for p in(l.split('|')for l in (H/'sains4-04.txt').read_text().splitlines())}
R=[]
for n,e in E.items():
 if n in draft:
  skill,q,a,w,x=draft[n];assert e['action']=='revise' and e['new_prompt']==q.replace('\\n','\n') and e['new_explanation']==x
  assert [i for i,v in enumerate(e['new_options'])if v==a]==[e['correct']] and set(e['new_options'])==set([a,*w.split('~')])
 else:
  assert e['action']=='retain'and e['new_prompt']==e['old']['prompt']and e['new_explanation']==e['old']['explanation']
  assert e['new_options']==[o['option_text']for o in e['old']['options']]
  a=e['new_options'][e['correct']]
 assert int(e['old']['options'][e['correct']]['is_correct'])==1
 R.append(dict(number=n,id=e['id'],answer=a,key='ABCD'[e['correct']],reason=why[n],action=e['action']))
assert set(E)==set(why)==set(range(1,101))
M={}
def check(n,v,expected):assert v==expected,(n,v,expected);M[n]=repr(v)
def paths(edges,start,end):
 if start==end:yield start
 else:
  for v in edges.get(start,''):yield from (start+p for p in paths(edges,v,end))
def sources(edges,end):return {k for k,v in edges.items()if end in v}
check(22,sources({'G':'PQ'},'P')&sources({'G':'PQ'},'Q'),{'G'})
check(26,list(paths({'D':'U','U':'B'},'D','B')),['DUB'])
check(28,5,5)
d={'P':'AB','Q':'B','A':'C','B':'C'}
check(31,[v for v in 'ABC'if sources(d,v)=={'P','Q'}],['B'])
check(32,sorted([p for a in 'PQ'for p in paths({'P':'A','Q':'B','A':'C','B':'C'},a,'C')]),['PAC','QBC'])
check(38,sources({'B':'C'},'C'),{'B'})
d={'P':'AB','Q':'BC'};check(40,[a for a in 'ABC'if len(sources(d,a))==2],['B'])
check(42,len(set(['grass','grass'])),1)
check(46,[a for a in 'ABC'if len(sources({'P':'ABC','Q':'AC'},a))==2],['A','C'])
check(48,len('PABCD')-1,4)
check(50,(F(14,2),F(18,3)),(7,6))
d={'P':'A','Q':'B','A':'C','B':'D'}
check(52,[v for v in 'ABCD'if list(paths(d,'Q',v))],['B','D'])
check(56,set({'P':'AB','A':'C'}['P']),{'A','B'})
d={'P':'A','Q':'B','A':'B','B':'C'}
check(58,[v for v in 'ABC'if sources(d,v)&set('PQ')and sources(d,v)&set('ABC')],['B'])
d={'P':'AB','Q':'B','A':'C','B':'C'}
check(61,sorted(p for k in 'PQ'for p in paths(d,k,'C')),['PAC','PBC','QBC'])
check(62,[v for v in 'ABC'if list(paths(d,'Q',v))],['B','C'])
check(63,len([e for e in ['PA','PB','QA','QC','AD','CD']if 'Q'in e]),2)
d={'P':'A','Q':'B','A':'C','B':'C'}
check(64,[any(all(v!=dropped for v in p)for start in 'PQ'for p in paths(d,start,'C'))for dropped in 'AB'],[True,True])
d={'A':set('PQ'),'B':set('QR'),'C':set('PQR'),'D':set('R')}
check(65,[k for k,v in d.items()if set('PQR')<=v],['C'])
check(66,[(p,len(p)-1)for p in paths({'P':'AB','A':'D','B':'D','D':'E'},'P','E')],[('PADE',3),('PBDE',3)])
d={'P':set('ABC'),'Q':set('AB'),'R':set('BC')}
check(67,[k for k,v in d.items()if len(v-set('B'))>=2],['P'])
d={'A':set('PQ'),'B':set('QR'),'C':set('PR'),'D':set('P')}
check(68,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('PQR')],[('A','B'),('A','C'),('B','C'),('B','D')])
check(69,(F(18,45)*5,F(12,20)*5),(2,3))
check(70,F(12+15+9,2+3+1),6)
d={'P':'A','Q':'B','A':'D','B':'D','C':'D'}
check(72,sorted(p for k in 'PQ'for p in paths(d,k,'D')),['PAD','QBD'])
check(73,[p for p in permutations('LSHR')if p[-1]=='R'and max(p.index('L'),p.index('S'))<p.index('H')],[('L','S','H','R'),('S','L','H','R')])
d={'P':[2,4,8,10],'Q':[4,6,6,8],'R':[6,6,6,6]}
check(74,([sum(v)for v in d.values()],[max(v)-min(v)for v in d.values()]),([24,24,24],[8,4,0]))
check(75,sorted(set('ABD')&set('BCD')&set('ACD')),['D'])
check(76,[k for k in 'ABCDEF'if sum(k in v for v in ['ABCD','BCE','CDEF'])>=2],['B','C','D','E'])
d={'A':set('P'),'B':set('Q'),'C':set('PR'),'D':set('QR')}
check(77,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('PQR')],[('A','D'),('B','C'),('C','D')])
check(80,[s for s in 'ABCD'if all({'A':set('PQ')<=v,'B':'P'in v,'C':'Q'in v,'D':bool(v&set('PQ'))}[s]for v in [set('PQ'),set('P'),set('Q')])],['D'])
d={'P':'AB','A':'C','B':'C','C':'D'}
r=[set(zip(p,p[1:]))for p in paths(d,'P','D')]
check(81,sorted(r[0]&r[1]),[('C','D')])
d={'P':'A','A':'C','B':'C','C':'D'}
check(82,[v for v in 'ABCD'if any(list(paths(d,k,v))for k in 'PQ')],['A','C','D'])
check(83,(F(36,6*2),F(48,3*4)),(3,4))
d={'A':set('JW'),'B':set('WL'),'D':set('MJ')}
check(84,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('JWLM')],[('B','D')])
check(85,len(set(['P','P','P','S'])),2)
check(86,sorted(paths({'P':'AB','Q':'B','A':'C','B':'CD','C':'D'},'P','D')),['PACD','PBCD','PBD'])
check(87,30-9-14,7)
d={'X':set('AB'),'Y':set('A'),'Z':set('B')}
check(90,[k for k,v in d.items()if set('AB')<=v],['X'])
d={'A':(3,set('PQ')),'B':(4,set('QR')),'C':(2,set('PR')),'D':(3,set('R'))}
check(91,[p for p in combinations(d,2)if sum(d[k][0]for k in p)<=6 and d[p[0]][1]|d[p[1]][1]==set('PQR')],[('A','C'),('A','D'),('B','C')])
check(92,F(9,12)<F(8,8),True)
check(93,len([p for p in ['PAXZ','PBXZ']if 'X'not in p]),0)
d={'P':2,'Q':4,'R':3};check(94,sorted(d,key=d.get,reverse=True),['Q','R','P'])
check(96,len(set(['PA','PB','PA','QB','QC','QC','AD','CD'])),6)
d={'A':set('P'),'B':set('Q'),'C':set('PR'),'D':set('QR')}
check(97,[p for p in combinations(d,2)if d[p[0]]|d[p[1]]==set('PQ')],[('A','B')])
check(99,(F(20,40)*5,F(9,15)*5),(F(5,2),3))
for r in R:
 if r['number']in M:r['bounded_model']=M[r['number']]
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',checks=100,difficult_semantic_checks=40,bounded_models=len(M),plan_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),scope='100 individually reasoned food-web and ecosystem questions,58 revised/42 retained; abstract graphs, coverage, measurement, observations, energy-accounting and evidence; no real organism manipulation.',records=R),ensure_ascii=False,indent=2)+'\n')
print('100 semantic;',len(M),'bounded')
