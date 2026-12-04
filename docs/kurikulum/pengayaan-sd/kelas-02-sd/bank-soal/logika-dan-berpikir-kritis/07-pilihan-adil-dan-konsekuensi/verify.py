"""Finite checks of selected numerical and rule-based aspects, not universal moral claims."""
from collections import Counter
from itertools import product,permutations,combinations
checks=[]
def ok(n,result):
 assert result,n
 checks.append(n)
def least_turns(counts,extra):
 counts=counts.copy();out=[]
 for _ in range(extra):
  k=min(counts,key=lambda k:(counts[k],k));counts[k]+=1;out.append(k)
 return out,counts
ok('31 max5',max(n for n in range(21)if 4*n<=20)==5)
ok('32 three each twoleft',divmod(11,3)==(3,2))
ok('34 onlyQequal',[k for k,v in{'P':[3,3,0],'Q':[2,2,2],'R':[3,2,1]}.items()if len(set(v))==1]==['Q'])
ok('41 total8',3*2+(3-1)*1==8)
ok('44 need2',4*2-6==2)
ok('51 counts332',Counter('ABCABCAB')=={'A':3,'B':3,'C':2})
ok('61 leastAAB',least_turns({'A':0,'B':1,'C':2},3)==(['A','A','B'],{'A':2,'B':2,'C':2}))
s='ABCABCABC';ok('62 next4',next(k for k in range(5)if Counter(s[:5+k])=={'A':3,'B':3,'C':3})==4)
base=Counter({'A':2,'B':1,'C':1,'D':0});target=Counter({k:2 for k in'ABCD'});opts=['DBDC','DBC','DDBC','DBDCA'];ok('63 oneofferedvalid',[s for s in opts if base+Counter(s)==target and all(a!=b for a,b in zip(s,s[1:]))]==['DBDC'])
ok('64 total15',4*3+(4-1)==15)
need=sum([2,3,1,2]);packs=min(k for k in range(5)if 3+3*k>=need);ok('65 packs2cost4left1',(packs,packs*2,3+3*packs-need)==(2,4,1))
costs={'P':2+2*4,'Q':3*4,'R':5+1*4};ok('66 R9',min(costs,key=costs.get)=='R'and costs['R']==9)
ok('67 mintransfers2',sum(max(0,2-n)for n in[4,1,1])==2 and[4-2,1+1,1+1]==[2,2,2])
ok('68 needdifferenttime',sum([4,3,2])==9 and any(3<n for n in[4,3,2]))
r={'P':[4,4,0],'Q':[3,3,2],'R':[2,2,2]};valid={k:8-sum(v)for k,v in r.items()if min(v)>=2};ok('69 Rleft2',max(valid,key=valid.get)=='R'and valid['R']==2)
a=[3,2,1];adds=[max(a)-n for n in a];ok('70 add012total3',adds==[0,1,2]and sum(adds)==3)
ok('72 capacityshort1',3-2==1)
ok('73 successfulequal',3-1+1==3)
books=['L1','L2','N1','N2'];assignments=[dict(zip('ABCD',v))for v in permutations(books)];valid=[a for a in assignments if a['A'][0]=='L'and a['B'][0]=='L'];ok('74 largeABnormalCD',valid and all(a['C'][0]==a['D'][0]=='N'for a in valid))
ok('75 randomnotguarantee',any(a['A'][0]!='L'or a['B'][0]!='L'for a in assignments))
ps=[(4*p+6*q,p,q)for p,q in product(range(4),repeat=2)if 2*p+3*q>=4];ok('76 min8twoP',min(ps)==(8,2,0))
allowed={'A':{'draw','write'},'B':{'write','arrange'},'C':{'draw'}};sol=[dict(zip('ABC',v))for v in permutations(['draw','write','arrange'])if all(x in allowed[k]for k,x in zip('ABC',v))];ok('77 uniquematching',sol==[{'A':'write','B':'arrange','C':'draw'}])
ok('78 left2',18-(3*4+2*2)==2)
s='AAB';targets=[''.join(p)for p in permutations('ABC')];ok('79 min1replacement',min(sum(a!=b for a,b in zip(s,t))for t in targets)==1)
a={'A':2,'B':4,'C':3};extra=12-sum(a.values());out=a.copy()
for k in'CAB'[:extra]:out[k]+=1
ok('81 final354',list(out.values())==[3,5,4])
opts=['CACB','CCAB','ACBC','CABA'];ok('82 onlyCACB',[s for s in opts if s[0]=='C'and Counter(s)=={'A':1,'B':1,'C':2}and all(a!=b for a,b in zip(s,s[1:]))]==['CACB'])
a=Counter({k:2 for k in'ABC'});a.update('ABCA');ok('83 final433',a=={'A':4,'B':3,'C':3})
ok('84 starvationcounterexample',Counter('AAAAA').get('B',0)==0 and Counter('AAAAA').get('C',0)==0)
def schedule_valid(seq):
 c={'A':2,'B':2,'C':1,'D':1}
 for k in seq:
  if c[k]>=2 and min(c.values())<2:return False
  c[k]+=1
 return True
ok('85 onlyACDBfails',[s for s in['ACDB','CDAB','DCBA','CDBA']if not schedule_valid(s)]==['ACDB'])
r={'P':(True,9,8),'Q':(True,11,6),'R':(True,8,9),'S':(False,7,5)};ok('86 Ponly',[k for k,(safe,t,c)in r.items()if safe and t<=10 and c<=8]==['P'])
ok('87 extra1',3*2+2-7==1)
ok('88 needwhole1',2*3-5==1)
s='ABCABCABC';c=Counter(x for i,x in enumerate(s,1)if i not in[4,5]);ok('89 cancelledthenAB',least_turns(dict(c),2)[0]==['A','B'])
records={'A':(1,8),'B':(0,3),'C':(0,5)};ok('90 Cpriority',min(records,key=lambda k:(records[k][0],-records[k][1]))=='C')
ok('91 Qfailsminimum',min([1,1,1])>=1 and min([3,1,0])<1)
allow={'A':set('PQ'),'B':set('QR'),'C':set('PR')};base={'A':'P','B':'R','C':'P'};changes=[('A','Q'),('B','Q'),('C','R'),('C','Q')];good=[]
for k,v in changes:
 a=base.copy();a[k]=v
 if len(set(a.values()))==3 and all(a[x]in allow[x]for x in a):good.append((k,v))
ok('92 onlyAtoQ',good==[('A','Q')])
ok('93 equal7left2',7==5+2 and 9-7==2)
costs=[(5*p+3*q,p,q)for p,q in product(range(4),repeat=2)if 4*p+2*q>=6];ok('94 cheapestPQ8',min(costs)==(8,1,1))
r={'P':(True,7,3),'Q':(True,8,4),'R':(True,8,5),'S':(False,9,2)};ok('95 Qbypriority',min((k for k in r if r[k][0]),key=lambda k:(-r[k][1],r[k][2]))=='Q')
opts=[[2,2,2],[3,2,1],[4,1,1],[3,3,0]];ok('96 only222',[v for v in opts if min(v)>=1 and max(v)-min(v)<=1]==[[2,2,2]])
times=[3,3,2,2];minimum=min(max(sum(times[i]for i in range(4)if mask[i]),sum(times[i]for i in range(4)if not mask[i]))for mask in product([False,True],repeat=4));ok('97 optimum5',minimum==5)
r={'P':(False,8),'Q':(True,7),'R':(True,6)};ok('98 Qeligiblewinner',max((k for k in r if r[k][0]),key=lambda k:r[k][1])=='Q')
extra={k:0 for k in'ABC'};waiting={'A':3,'B':2,'C':1};out=[]
for _ in range(2):k=min(extra,key=lambda k:(extra[k],-waiting[k]));out.append(k);extra[k]+=1
ok('99 additionsAB',out==['A','B'])
print(f'{len(checks)} finite aspects PASS')
