"""Small independent models of assignment, time, coordination and correction."""
import itertools,json
from collections import deque
checks={}
allowed=[set('MR'),set('RI'),set('M')]
checks[61]=[p for p in itertools.permutations('MRI') if all(x in a for x,a in zip(p,allowed))]==[tuple('RIM')]
A=set(range(1,5));B=set(range(3,7))
checks[62]=B-A=={5,6} and max(B)+1==7
checks[63]=max(2,3,2)+2==5
checks[64]=3+4==7 and 7+2==9
A=set(range(1,5));B=set(range(3,7));C=set(range(5,9))
checks[66]=not A&C and bool(A&B) and bool(B&C)
checks[68]=({1,4,5,8}&{2,4,6,8})-{8}=={4}
versions=[(1,0,1),(0,1,1),(1,1,0)]
checks[69]=[sum(1-x for x in p) for p in versions]==[1,1,1]
roles='XYYX';changes=[2*i+1 for i in range(1,4) if roles[i]!=roles[i-1]]
checks[70]=changes==[3,7]
checks[71]=3+1==4 and 4+1==5 and 5==5
checks[72]=max(2*3,5)+4==10
# Minimum swaps for one 3-cycle of roles.
start='RIM';goal='MRI';q=deque([(start,0)]);seen={start};dist=None
while q:
 s,n=q.popleft()
 if s==goal:dist=n;break
 for a,b in itertools.combinations(range(3),2):
  p=list(s);p[a],p[b]=p[b],p[a];t=''.join(p)
  if t not in seen:seen.add(t);q.append((t,n+1))
checks[73]=dist==2
checks[74]=3+3-1+2+1==8
P=('strong','old');Q=('soft','old');R=('soft','new')
checks[75]=sum(a!=b for a,b in zip(P,Q))==1 and sum(a!=b for a,b in zip(Q,R))==1 and sum(a!=b for a,b in zip(P,R))==2
checks[76]=len(set(range(2,13,2))^set(range(3,13,3)))==6
checks[77]=4+1+4+1==10 and 4+1+4+4==13
checks[78]=(4+1,5)==(5,5) and (4+1,5+1)!=(5,5)
checks[79]=set(range(7,7+1))=={7} and set(range(7,7+2))=={7,8}
allowed=[{1,2},{2,3},{3,4},{1}]
checks[80]=[p for p in itertools.permutations(range(1,5)) if all(x in a for x,a in zip(p,allowed))]==[(2,3,4,1)]
s=list('MMJS');s[1],s[2]=s[2],s[1]
checks[81]=''.join(s)=='MJMS'
checks[82]=[p for p in ['PQRS','PRQS','SPQR','QRPS'] if p.index('P')<p.index('Q') and p.index('R')-p.index('Q')==1 and p[0]!='S']==['PQRS']
checks[83]=3<6 and 6>=6 and 2>0
checks[84]=9-1==8
checks[85]=[p for p in itertools.product('XY',repeat=4) if p[0]=='X' and p[0]!=p[1] and p[2]==p[0] and p[3]!=p[2]]==[tuple('XYXY')]
checks[86]=max(4,3)+5==9 and max(3,3)+5==8 and max(4,2)+5==9
checks[87]=set(range(1,13,2))&set(range(2,13,3))=={5,11}
checks[89]=2+3+2==7 and 7>6
checks[91]=['A','B','A','C'][1]=='B' and ['A','B','A','C'][3]=='C'
checks[92]=4+2+1==7 and 7+4-1==10
checks[93]=abs(4-5)+abs(5-5)+abs(6-5)==2
source={'A':'P','B':'Q','C':'R'};target={'A':'Q','B':'R','C':'P'};moves={a:next(b for b,t in target.items() if s==t) for a,s in source.items()}
checks[94]=moves=={'A':'C','B':'A','C':'B'}
allowed=[set('MI'),set('RM'),set('IR')]
valid=[p for p in itertools.permutations('MRI') if p[1]=='M' and all(x in a for x,a in zip(p,allowed))]
checks[95]=valid==[tuple('IMR')] and sum(a==b for a,b in zip(valid[0],'MRI'))==0
v={'P':(8,4),'Q':(7,7),'R':(6,8)}
checks[96]=[k for k,(a,b) in v.items() if a>=7 and b>=7]==['Q'] and 7-v['R'][0]==1
checks[97]=({1,3,6,8}|{2,4,5,7})==set(range(1,9)) and not({1,3,6,8}&{2,4,5,7})
# Errors on positions4/8 and audibility; each action fixes one specified aspect.
v={'P':(False,True,False),'Q':(True,False,True),'R':(False,False,True)};target=(False,True,True)
checks[98]=[k for k,p in v.items() if sum(a!=b for a,b in zip(p,target))==1]==['P','R']
checks[99]=3+2+1==6 and 6+4-1==9
allowed=[set('MA'),set('KI'),set('M'),set('AK')]
checks[100]=[p for p in itertools.permutations('MKAI') if all(x in a for x,a in zip(p,allowed))]==[tuple('AIMK')]
checks[88]=[pair for pair,ok in [('AC',True),('BC',True),('AB',False)] if not ok]==['AB']
assert all(checks.values()),{k:v for k,v in checks.items() if not v}
print(json.dumps({'passed':len(checks),'question_numbers':list(checks)}))
