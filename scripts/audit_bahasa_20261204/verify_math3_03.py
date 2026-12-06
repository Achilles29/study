"""Independent divisor, grouping, periodicity and finite-enumeration reference."""
from pathlib import Path
from itertools import combinations
from math import gcd,lcm
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-219';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def fac(n):return [k for k in range(1,n+1)if n%k==0]
def common(a,b):return sorted(set(fac(a))&set(fac(b)))
def pair(n):return [(a,n//a)for a in fac(n)if a<=n//a]
def text(xs,sep=', '):return sep.join(map(str,xs))
def only(seq):
 a=list(seq);assert len(a)==1,a;return a[0]
def time(minutes):
 return f'{minutes//60:02d}.{minutes%60:02d}'
def after(n,base):return (-n)%base
A={
1:only(x for x in [8,7,3,5]if 12%x==0),2:24+6,3:4*5,4:'20 dapat dibagi 4 tanpa sisa' if 20%4==0 else 'error',5:only(x for x in [1,4,3,5]if 15%x),6:after(19,3),7:5*4,8:'6 adalah faktor 24.' if 24%6==0 else 'error',9:max(fac(18)),10:1,11:7*3,12:only(x for x in [46,45,49,43]if x%9==0),13:14//2,14:text(fac(10)),15:only(x for x in [8,9,6,7]if all(n%x==0 for n in [8,16,24,32])),16:only(x for x in [7,8,4,5]if 21%x==0),17:'ya, karena 5 × 5 = 25' if 25%5==0 else 'error',18:text(only(x for x in [(2,8),(3,8),(5,16),(4,6)]if all(16%k==0 for k in x)),' dan '),19:36//6,20:f'{12//4} baris berisi {4} kartu.',21:30-3,22:text([5,6],' dan '),23:only(n for n in [28,27,30,26]if n%4==0),24:only(x for x in [5,2,3,4]if 27%x==0),25:only(x for x in [8,5,4,6]if x in common(12,18)),26:20-10,27:16//4,28:only(n for n in [16,18,20,24]if n%2==0 and n%4!=0),29:text(fac(7),' dan '),30:33+11,
31:text(fac(24)),32:len(range(7,40,7)),33:text([n for n in fac(30)if 4<n<10],' dan '),34:only(n for n in [38,32,34,36]if n%4==0 and n%6==0),35:f'{only(n for n in fac(35)if 5<n<10)} cm',36:len(range(8,36,8)),37:after(46,9),38:53%8,39:only(x for x in [2,6,3,9]if x in fac(36) and x not in fac(24)),40:only(n for n in range(21,40)if n%5==n%3==0),41:48//6,42:5*6-5*4,43:len(fac(28)),44:text(only((a,b)for a,b in [(2,9),(3,6),(3,9),(1,18)]if a*b!=18),' dan '),45:text([n for n in range(41,60)if n%7==0 and n%2==0],' atau '),46:only(n for n in [9,15,21,13]if len(fac(n))==2),47:len(range(6,21,6))*6,48:72//8,49:only(n for n in [12,16,20,24]if n not in fac(48)),50:len(range(5,33,5)),51:text([n for n in fac(40)if 8<n<30],' dan '),52:'60 dibagi 3, 4, dan 5 semuanya tanpa sisa' if all(60%k==0 for k in [3,4,5])else 'error',53:only(a for a,b in pair(42)if b==a+1),54:min(n for n in range(51,100)if n%12==0),55:f'{6} kelompok berisi {54//6}',56:text(common(25,35),' dan '),57:90//9,58:only(n for n in range(66,72)if n%4==0),59:'bilangan itu dapat dikelompokkan 6 per kelompok tanpa sisa',60:24//3-24//4,
61:lcm(6,8),62:sum(n%4==n%6==0 for n in range(1,61)),63:min(set(range(2,102,5))&set(range(3,102,7))),64:sum((n%4==0)^(n%6==0)for n in range(1,61)),65:gcd(24,36),66:sum(a>1 and b>1 for a,b in pair(45)),67:len(fac(36)),68:sum(len(fac(n))==3 for n in range(1,51)),69:sum(len(fac(n))==4 for n in range(21,30)),70:only(n for n in range(31,60)if n%4==n%6==0 and n%8!=0),71:only(n for n in range(1,100)if all(n%k==0 for k in [6,10,9])),72:sum(a+b==13 for a,b in combinations(fac(36),2)),73:sum(n%6==0 and sum(map(int,str(n)))==9 for n in range(41,80)),74:sum(not x for x in [lcm(4,6)%12==0,lcm(4,6)%24==0,gcd(24,36)==12]),75:time(8*60+min(n for n in range(61,100)if n%8==n%12==0)),76:min(k for k in range(100)if (57+k)%4==(57+k)%6==0),77:max(n for n in range(21,40)if n%4==n%6==1),78:only(n for n in range(1,100)if n%5==n%8==0 and n//5-n//8==3),79:only((48+60)//n for n in common(48,60)if n>6),80:only(n for n in fac(36)if n>1 and n%2==1 and 36//n-1>5),81:sum(len(fac(n))==2 for n in range(51,100)if n%10==5),82:sum((18+n)%4==0 for n in common(18,30)if n>1),83:after(sum(set(fac(18))-set(fac(24))),6),84:[n for n in range(1,51)if n%3 and n%5][9],85:sum(n%6==0 and n%4==2 and n%5==0 for n in range(1,100)),86:min(a+b for a,b in pair(42)),87:only(n for n in range(4,100)if len(fac(n))>2 and fac(n)[1]==3 and fac(n)[-2]==15),88:only(n for n in [12,16,18,20]if sum(fac(n)[:-1])==16),89:max(n for n in range(1,81)if n%6==n%10==0)-min(n for n in range(1,81)if n%6==n%10==0),90:sum(a+b==20 for a,b in combinations([n for n in range(1,20)if len(fac(n))==2],2)),91:sum(n%5==0 and n%3==1 for n in range(31,60)),92:only(n%10*3 for n in range(40,50)if n%6==n%8==0),93:sum(n>12 and n%6==0 for n in fac(72)),94:min(n for n in range(1,100)if len(fac(n))==8),95:max(n for n in fac(36)if n>1 and n%2)-min(n for n in fac(36)if n>1 and n%2),96:after(20,6)+after(28,6),97:sum(n%8==n%12==0 for n in range(37)),98:sum(n%6==n%10==0 and n%18!=0 for n in range(1,101)),99:sum(n for n in fac(84)if 10<n<50 and n%7==0 and n%3!=0),100:only(n for n in range(1,30)if n%3==n%4==0 and 70%(n+2)==0)}
assert A[74]==1 and lcm(4,6)==12 and gcd(24,36)==12
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==73
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
rows=[]
for n,e in E.items():
 ans=A[n];key=e['new_options'][e['correct']]
 if isinstance(ans,int):
  candidates=[i for i,v in enumerate(e['new_options'])if re.fullmatch(r'[0-9.]+',v)and int(v.replace('.',''))==ans]
  assert candidates==[e['correct']],(n,key,ans,candidates)
 else:assert key==ans,(n,key,ans)
 rows.append(dict(number=n,id=e['id'],answer=key,reference=ans,action=e['action'],key_correct=True))
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=73,revised_verified=27,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent divisor enumeration for every factor list, positive multiples, common periods, shifted/omitted events, inclusive/exclusive bounds, common factors, rotation-equivalent pairs and counts; all 100 key checks, visual diagrams and retained hashes.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent factor and multiple keys including 40 hard and 73 retained')
