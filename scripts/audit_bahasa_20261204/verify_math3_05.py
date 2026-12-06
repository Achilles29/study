"""Independent finite sequences, shape equalities, indices, and optimization."""
from pathlib import Path
from itertools import product,permutations
import json,hashlib,re
S=Path(__file__).resolve().parent/'stage-221';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def only(seq):
 a=list(seq);assert len(a)==1,a;return a[0]
def seq(start,steps,count):
 a=[start]
 for i in range(count-1):a.append(a[-1]+steps[i%len(steps)])
 return a
def cyc(group,n):return group[(n-1)%len(group)]
def groups(n):return [k for k in range(1,n+1)for _ in range(k)]
def cond84():
 x=8
 for _ in range(5):x=x+3 if x%2==0 else x-1
 return x
b90=seq(2,[3],8);diff90=[(a,b)for a,b in zip([2,5,8,12,14,17,21,23],b90)if a!=b];assert diff90==[(12,11),(21,20)]
n99=max(n for n in range(1,31)if 4+3*(n-1)<=30)
p67=seq(1,[4],20);q67=seq(3,[6],20);m67=min(set(p67)&set(q67))
A={
1:13+4,2:76-7,3:60-23,4:80-46,5:28+19,6:12+2*5,7:cyc(['merah','biru','biru'],4),8:cyc('ABC',7),9:27+13-32,10:'18 + 12 = 20 + 10' if 18+12==20+10 else 'error',11:seq(2,[2],5)[-1],12:3+3,13:74-10,14:19-5+1,15:cyc(['kuning','hijau'],3),16:41+5,17:3*6,18:'nilai di kedua sisi sama' if 15+7==22 else 'error',19:cyc(['kotak','lingkaran'],5),20:45-18,21:50-2*4,22:10+3,23:9+6-8,24:f'{4} dan {4+2}',25:100-25,26:36-30,27:40-8,28:cyc(['lingkaran']*5+['bintang'],6),29:14-6,30:20-20,
31:seq(4,[3,5],4)[-1],32:seq(70,[-4,-6],4)[-1],33:cyc(['lingkaran','kotak','segitiga','kotak'],10),34:60-(48-17),35:36+5,36:27-8+3,37:5+4*(2+1),38:cyc([1,2,2],14),39:75-(28+19),40:seq(3,[6],20).index(27)+1,41:18+(13-8),42:2*(29-12),43:14+9-13,44:seq(2,[2,4,6],5)[-1],45:next(n for n in seq(94,[-9],11)if n<60),46:' dan '.join(cyc(['merah','putih','biru'],i)for i in [17,18]),47:26+7-18-5,48:4+2+2*2,49:only(n for n in range(101)if n+8==35 and n-7==20),50:only(n for n in range(43)if 42-n==n+8),51:('ABBC'*3).count('B'),52:sum([1,3,5]),53:f'Kurangi {58-55} dari 9 sehingga kotak {55+9-58}.',54:38-4*7,55:seq(10,[-2,5],4)[-1],56:9+3*(4-1),57:min(set(seq(0,[3],20))&set(seq(2,[4],20))),58:cyc([4,4,7,9],11),59:37-3*5,60:abs((31-14)-14),
61:groups(12)[22],62:sum(k for k in groups(12)[:23] if k%2),63:seq(2,[3,5],10)[-1],64:seq(20,[-4,7],11)[-1],65:seq(5,[2,4,-1],10)[-1],66:min(n for n in range(101)if n*(7-3+2)>=50),67:f'urutan {p67.index(m67)+1} di A dan {q67.index(m67)+1} di B',68:sum(set(seq(2,[5],8))&set(seq(1,[3],8))),69:only(abs(y-x)for x,y in product(range(40),repeat=2)if x+y==27 and 2*x+y==38),70:only(z for x,y,z in product(range(36),repeat=3)if x+y==35 and y+z==29 and x+z==32),71:only(x+y for x,y in product(range(53),repeat=2)if 2*x+y==52 and x+2*y==47),72:only(2*y for x,y in product(range(41),repeat=2)if x+y==40 and x-y==8),73:sum(n+9<25 and n-3>8 for n in range(21)),74:sum(n+17<=40 and n-5>=12 for n in range(31)),75:max(a+b-c+d for a,b,c,d in permutations([1,2,3,4])),76:[n for i,n in enumerate(seq(3,[4],20),1)if i not in (4,7)][5],77:sum(cyc('RRBYB',i)=='R' for i in range(1,24))-sum(cyc('RRBYB',i)=='B' for i in range(1,24)),78:next(i for i,n in enumerate(seq(5,[3],40),1)if n>40 and n%2==0),79:(3-1+7*4)%10+1,80:('ABCD'*12)[3:].replace('B','')[9],
81:only(z for x,y,z in product(range(31),repeat=3)if all(sum(v)==30 for v in [(8,x,10),(15,6,9),(7,y,z),(8,15,7),(x,6,y),(10,9,z)])),82:only(3+2*i for i in range(100)if 3+2+3*i==23),83:next(a for a,b in zip(seq(2,[3],30),seq(5,[2],30))if a==b),84:cond84(),85:sum(n for n in range(1,21)if n+(5 if n%2==0 else 2)==17),86:seq(1,[2],6)[-1]+seq(10,[3],6)[-1],87:sum(2+3*c+4*r for r,c in product([0,2],repeat=2)),88:only(max(r,b,y)for r,b,y in product(range(15),repeat=3)if r+b==9 and b+y==11 and r+y==14),89:max(n for n in range(1,31)if sum(range(1,n+1))<=30),90:f'Dua tindakan: {diff90[0][0]} menjadi {diff90[0][1]}, {diff90[1][0]} menjadi {diff90[1][1]}.',91:28-2*(7-3+7),92:sum(cyc([1,1,0,0],i)==cyc([1,0,0],i)==1 for i in range(1,13)),93:seq(2,[2,3],30).index(27)+1,94:sum(sum(range(2,n+1))for n in range(2,6)),95:sum(seq(15-2*3,[3],6)[1:]),96:seq(5,[3,-1],7)[-1],97:next(i for i,x in enumerate(seq(3,[2],20),1)if x>20-x),98:only(n for n in range(10,100)if sum(map(int,str(n)))==9 and n-int(str(n)[::-1])==27),99:f'{n99} persegi dan {30-(4+3*(n99-1))} stik',100:next(i for i,(a,b) in enumerate(zip(seq(4,[3],20),seq(30,[-2],20)),1)if a>b)}
assert set(A)==set(E)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==68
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
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(dict(status='passed',count=100,hard_count=40,retained_verified=68,revised_verified=32,plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),method='Independent sequence generation, finite symbol-balance and inequality enumeration, periodic indexing, step/term distinction, correction counts, grid and single-row sticks optimization; all100, 8 visual inputs, retained hashes.',checks=rows),ensure_ascii=False,indent=2)+'\n')
print('100 independent pattern keys including40 hard and68 retained')
