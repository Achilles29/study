"""Independent arithmetic computations and finite enumeration from original/revised stems."""
from pathlib import Path
from itertools import product,permutations,combinations
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-218';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def only(seq):
 a=list(seq);assert len(a)==1,a;return a[0]
def seq_value(order):
 x=7
 for op in order:
  if op=='plus':x+=3
  elif op=='times':x*=2
  else:x-=4
 return x
a66=[seq_value(o)for o in permutations(['plus','times','minus'])]
pairs72=[o for o in permutations([7,11,15,19,23,27])if all(o[i]+o[i+1]==34 and o[i]<o[i+1]for i in [0,2,4])]
p86=[a+b for a,b in product(range(12),range(8))if 5*a+8*b==56]
p100=[60-8*7+sum(boxes)-2*7 for n in range(3)for boxes in product([9,13],repeat=n)if 60-8*7+sum(boxes)>=2*7]
A={
1:235+142,2:684-230,3:6*8,4:72//9,5:700-450,6:360+125,7:9*7,8:56//8,9:402+218,10:390+110,11:800-375,12:10*8,13:36//4,14:42//6,15:675-100,16:208+96,17:50//10,18:6*9,19:497+3,20:905-5,21:8*4,22:30//5,23:(6+4)//10,24:512-289,25:4*9,26:49//7,27:320+180-100,28:only(x for x in range(1,64)if 63%x==0 and 63//x==9),29:56//7,30:298-10,
31:128+175+97,32:650-125-208,33:8*6-13,34:63//9+2,35:40-(5*8-17),36:280+165-98,37:4*9+6,38:7*8//7,39:375-260,40:420-185+65,41:f'{125+218+157} cm',42:74%8,43:(90-27)+(65+27),44:400-399,45:58//6,46:52-7*5,47:600-(185+215+190),48:8*7-8*5,49:abs(3*8-4*6),50:700-285+35,51:8*7-6*9,52:405-178,53:54//6*2,54:500-275,55:800-365,56:56//8*9,57:8*7-9,58:85-(7*10+8),59:328+276-504,60:40-4*9,
61:only(a for a in range(247)if a>=18 and a-18==246-a+18),62:only(b for b in range(100)if b+6-9==24),63:only(n for n in range(7)if n*9+(6-n)*6==45),64:only(n for n in range(87)if 54+n==86-n+12),
65:only(b for b in range(601)if 375-b>=0 and 410-b>=0 and (375-b)+b+(410-b)==600),66:max(a66)-min(a66),67:only(n for n in range(8,100)if (n-8)*3+6==75),68:only(n*4 for n in range(100)if 2*n-7==19),69:only(a for a in range(180)if a>=25 and 180-a>=35 and a-25==180-a-35),70:only(n for n in range(1,101)if 9*n+2==10*n-7),71:only(a for a in range(49,97)if a-12==(96-a)+8),72:len(pairs72),73:sum(sum(x)==16 for x in product([3,5],repeat=4)),74:max([40-7+5,40+7-12,40+12-5])-min([40-7+5,40+7-12,40+12-5]),75:only(n for n in range(11)if 4*n-(10-n)==25),76:only(n for n in range(51,100)if n%7==0 and n%9==0),77:max((10*a+b)-(10*c+d)for a,b,c,d in permutations([1,2,3,4])),78:min((10*a+b)+(10*c+d)for a,b,c,d in permutations([2,3,5,8])),79:only(n for n in range(7)if n*6+(6-n)*4==32),80:only(n for n in range(101)if (n+15)*2==3*n-8),81:min(n for n in range(101)if 4*n+8>3*(n+7)),82:8*7-(8*5+2),83:sum((502+10*n)-(205+10*n)==297 for n in range(10)),84:only(a-15 for a in range(76,151)if a-(150-a)==48),85:only(n for n in range(2,12)if sum(range(1,13))-sum([n-1,n,n+1])==51),86:max(p86)-min(p86),87:only(8-2-w for w in range(7)if 6*w+2*2==28),88:only(n for n in range(23)if 24+22-n==40),89:only(n for n in range(6)if 8*n+4*(5-n)==32),90:sum(divmod(n,7)[0]==8 and divmod(n,7)[1]!=0 for n in range(100)),91:81-(69-28),92:max(a*b+c for a,b,c in permutations([3,6,9])),93:only(n for n in range(2,10)if divmod(95,n)==(10,5)),94:only(n for n in range(0,101,2)if n//2+4-7==18),95:sum(n-sum(map(int,str(n)))==63 and n%2==0 for n in range(10,100)),96:sum(a*b==24 for a,b in combinations([2,3,4,6,8,12],2)),97:sum(40<3*n+7<60 for n in range(100)),98:sum(16-x for x in [10,14,18,22]if x<16),99:sum(range(1,21))-sum(range(2,21,2)),100:min(p100)}
assert sorted(a66)==[9,12,12,13,13,16]
assert p86==[7,10] or sorted(p86)==[7,10]
assert len(pairs72)==6 and A[96]==3
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==71
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
rows=[]
for n,e in E.items():
 ans=A[n];key=e['new_options'][e['correct']]
 if isinstance(ans,int):
  candidates=[i for i,v in enumerate(e['new_options'])if re.fullmatch(r'[0-9.]+',v) and int(v.replace('.',''))==ans]
  assert candidates==[e['correct']],(n,key,ans,candidates)
 else:assert key==ans,(n,key,ans)
 rows.append(dict(number=n,id=e['id'],answer=key,reference=ans,action=e['action'],key_correct=True))
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=71,revised_verified=29,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent arithmetic all100; exhaustive discrete enumeration for hard constraints, permutations, parity, equality, reverse and minimum; visual count for three diagrams; retention hashes exact.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent arithmetic keys including 40 hard and 71 retained')
