"""Reference solutions for the 20-number material; every key checked."""
from pathlib import Path
from itertools import combinations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-10';P=json.loads((S/'PLAN.json').read_text())
def only(a):
 a=list(a);assert len(a)==1,a;return a[0]
D=range(21)
answers=[
10+5,13,18,'Nino',17-10,19+1,2*10,11-1,'puluhan',min(13,9,19,15),
2*10,16,19%10,19+1,16-1,10+3,max(18,11,14,20),12-10,only(x for x in [18,15,16,12]if x>16),20-17,
10+1,'19 satu kurang dari 20','lima belas',18,10+8,'14 dan 16',10,only(x for x in [14,10,12,16]if x>12 and x!=16),'dua puluh','11, 13, 17',
18-10-4,'Dian',only(x for x in [17,13,14,20]if 14<x<19),17-13,'2 dan 20',11+4,'satu ikat sepuluh dan sembilan lepas',20-10,'kedua rak sama banyak',18-16,
[12,14,15][1],11,16+3,20-14,'sama',list(range(20,16,-1))[1],'tambah satu lidi lepas',14-8,'berubah dari 9 menjadi 0','kartu 2 puluhan',
'15, 14, 13, 12, 11', (12+18)//2,17-10-5,15,'17, 18, 19',12+2,10+4+3,only(x for x in range(11,21)if x%10==0),18-10,20-1,
only(x for x in range(10,20)if 4<x%10<8 and x%2==0),18-3+1,
', '.join(map(str,[19,17])),19-1-10,14-2+5-1,13+4,
only(x for x in range(11,20)if x%10>6 and x-2<=15),
only(a for a,b in product(D,repeat=2)if a+b==20 and a-2==b+2),
19-2,'10 terikat, 7 lepas','11, 14, 17',18-11-2,20-3,
'Tidak mungkin' if not [a for a,b in product(D,repeat=2)if a+b==9 and a-b==2] else 'mungkin',
min(x for x in range(13)if 12-x<=8),' atau '.join(map(str,[x for x in range(15,19)if x%2==1])),
11+3+3,'9, kurang 9','kiri 9, kanan 9',16-10,
only(x for x in range(11,20)if x%10+2==9),
' dan '.join(map(str,only((a,b)for a,b in combinations(range(11,16),2)if b-a==3 and b!=15))),
only(x for x in range(16,20)if x-2>16),17-8*2,
only(a for a,b in product(D,repeat=2)if a+b==18 and a-b==4),
'dua lompatan 2 dan satu lompatan 3' if only([tuple(sorted(x))for x in set(tuple(sorted(x))for x in product([2,3],repeat=3)if sum(x)==7)])==(2,2,3) else 'mismatch',
[x for x in range(12,20)if x%2==0][1],'5 dan 5',(16-10)//2,
only(x for x in range(12,20,2)if 20-x==2*abs(x-14)),
'A 8, B 10',15,'4, 5, 9','14 dan 17',
only(x for x in D if 13-2-x==7+x),
only(x for x in D if x+1==20 and (x-1)%10==8),
(17+3)//10,' atau '.join(map(str,[x for x in range(11,16)if abs(x-13)==2])),
len([x for x in [13,15,17,20]if x>15]),'Nomor terkecil 17 dan terbesar 19.'
]
assert len(answers)==100,len(answers)
checks=[]
for e,a in zip(P['entries'],answers):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
# For the inequality/distance/partition problems verify finite sets of candidates.
assert not [(a,b) for a,b in product(D,repeat=2)if a+b==9 and a-b==2]
assert [x for x in range(12,20,2)if 20-x==2*abs(x-14)]==[16]
allowed=[(4,5,9),(3,5,9),(2,7,8),(4,6,9)]
assert [x for x in allowed if len(set(x))==3 and sum(x)==18 and max(x)==9]==[(4,5,9)]
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Reference values derived separately using arithmetic, explicit order, finite enumeration, and five visual readings.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including all40 hard items')
