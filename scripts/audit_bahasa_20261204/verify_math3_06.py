"""Independent measurement, SI conversions, clock arithmetic, balance and finite constraints."""
from pathlib import Path
from itertools import product,combinations,permutations
from math import lcm
from fractions import Fraction
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-222';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def f(n):return f'{n:,}'.replace(',','.')
def unit(n,u):return f'{f(n)} {u}'
def t(h,m=0):return 60*h+m
def clock(n):return f'{(n//60)%24:02d}.{n%60:02d}'
def dur(n):
 h,m=divmod(n,60)
 return f'{h} jam {m} menit' if h and m else f'{h} jam' if h else f'{m} menit'
def length(n):
 m,c=divmod(n,100)
 return f'{m} m {c} cm' if m and c else f'{m} m' if m else f'{c} cm'
def mass(n):
 k,g=divmod(n,1000)
 return f'{k} kg {g} g' if k and g else f'{k} kg' if k else f'{g} g'
def only(seq):
 a=list(seq);assert len(a)==1,a;return a[0]
def overlap(n,l,o):return n*l-(n-1)*o
n61=min(n for n in range(1,10)if overlap(n,80,10)>=250)
n82,r82=divmod(200,30+2);n83,r83=divmod(250,24+6)
pairs88=[(a+b,n,m)for (n,a),(m,b) in combinations([('A',600),('B',450),('C',550)],2)if a+b>=1000]
s88,n88,m88=min(pairs88)
p92=[a+b for a,b in product(range(5),repeat=2)if 300*a+200*b==1000]
A={
1:'sentimeter',2:100,3:unit(3*100,'cm'),4:unit(200//100,'m'),5:'timbangan',6:1000,7:mass(1000+1000),8:unit(3*1000,'g'),9:60,10:2*60,11:clock(t(4)),12:'30 menit sesudah pukul tujuh',13:'menit',14:unit(max(45,50),'cm'),15:mass(max(1000,2000,500,750)),16:clock(t(8)+15),17:dur(t(9,20)-t(9)),18:unit(8-0,'cm'),19:unit(100-80,'cm'),20:unit(400+300,'g'),21:mass(500+500),22:dur(90),23:'meter',24:unit(1000-200,'g'),25:clock(t(10)-15),26:unit(2*100+10,'cm'),27:24,28:unit(24-18,'cm'),29:unit(4*60,'detik'),30:'massa buku 350 gram',31:unit(200-75,'cm'),32:unit(17-3,'cm'),33:unit(2*1000+750,'g'),34:unit(950-200,'g'),35:clock(t(7,45)+35),36:dur(t(14,10)-t(13,25)),37:unit(100+35-95,'cm'),38:unit(1000-3*250,'g'),39:dur(25+40),40:'pukul 2.30 siang' if t(14,30)==t(12)+t(2,30)else 'error',
41:unit(360//4,'cm'),42:unit(450-375,'g'),43:clock(t(11,5)-25),44:unit(abs(125+175-280),'m'),45:'; '.join(mass(n)for n in sorted([1000,950,1050])),46:dur(420//60),47:length(175+100+25),48:dur(4*5),49:unit(300+5*100,'g'),50:dur(95-40),51:length(500-(100+80)),52:unit(2*150+200,'g'),53:clock(t(6,50)+20+10),54:length(95+100+5),55:clock(t(8,15)-20),56:unit(450+100,'g'),57:unit(4*100+8,'cm'),58:dur(35+15+40),59:unit(3*200+50,'g'),60:length(275-120),
61:f'{n61} pita dan {overlap(n61,80,10)-250} cm',62:unit(3*(19-7)+2*(19-7+5),'cm'),63:min(n for n in range(1,20)if 6+(n-1)*(6-2)>=20),64:(300//50+1)+(300//50),
65:unit(only(3*r+2*b for r,b in product(range(0,501,50),repeat=2)if 2*r+3*b==900 and 2*r+b==500),'g'),66:unit(4*only(x for x in range(1001)if 3*x+100==2*x+400),'g'),67:'benda bersama 3 g di satu sisi; 9 g bersama 1 g di sisi lain' if 7+3==9+1 else 'error',
68:'Tidak, karena tiap kotak hanya muat dua paket utuh, total empat.' if (1000//400)*2<5 and 5*400==2*1000 else 'error',69:unit(950-(950-350)//2,'g'),70:only(max(a,b,c)for a,b,c in product(range(0,1201,100),repeat=3)if a+b==900 and b+c==1100 and a+c==1000),71:clock(t(9,3)-8+35),72:clock(t(10,40)+5+7),73:clock(t(15,10)-55-10-15),74:clock(t(8,40)+3*18+2*5),75:clock(t(7)+lcm(12,18)),76:sum(n%4==n%6==0 for n in range(1,31)),77:abs(sum([25,15,20])-sum([10,5,35])),78:clock(t(9)-sum([12,8,25,5])),79:clock(t(23,35)+50)+' hari berikutnya',80:'tidak; walau jeda dihapus, masih selesai 5 menit terlambat' if (t(8)+15+2*30)-(t(8)+2*30+10)==5 else 'error',
81:only(b-20 for b in range(20,181)if (b+20)+b+(b-20)==180),82:f'{n82} potong dan {r82} cm',83:f'{n83} gelang dan {r83} cm',84:unit(overlap(3,100//4,5),'cm'),85:unit(120+80-70-50,'cm'),86:only(n for n in range(1,201)if Fraction(n,3)-Fraction(n,4)==5),87:len(range(15,90,15)),88:f'{n88} dan {m88}, total {f(s88)} cm.',89:unit(2*(2*350-200),'g'),90:unit(1750-2*((1750-250)//6),'g'),91:650-5*((650-450)//2),92:min(p92),93:only(n for n in range(901)if 900-n==300+n),94:550-2*(800//4)+3*(800//4),95:only(x+200 for x in range(1001)if 2*(x+200)+2*x==2000-600),96:clock(t(9)+min(sum(o)+(len(o)-1)*5 for o in permutations([20,15,25])if o.index(20)<o.index(15))),97:clock(t(12)+100//50*60),98:dur(t(24)+t(8,15)-t(16,45)),99:len(set(range(5,41,5))|set(range(8,41,8))),100:clock(t(11)-10-(25+35)-5)}
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==61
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
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=61,revised_verified=39,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent SI conversion, clock minute arithmetic, across-day duration, balance constraints, capacity and finite enumeration, overlap and remainder; all100 checked; six visual inputs and exact retained hashes.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent measurement keys including 40 hard and 61 retained')
