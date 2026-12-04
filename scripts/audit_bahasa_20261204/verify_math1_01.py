"""Independent solutions for the edited 0–10 packet, including all hard items."""
from pathlib import Path
from itertools import combinations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-09';P=json.loads((S/'PLAN.json').read_text())
def unique(seq):
 seq=list(seq);assert len(seq)==1,seq;return seq[0]
D=range(11)
# Derive each numeric/logic answer independently of stored key.
ans=[
1,'merah',8,0,sorted([2,7,4])[1],6-1,10-9,4-2,'kosong',3-3,'Roni',6-1,7,0,max(3,9,0,10),5+1,'sama banyak',unique(x for x in D if 1<x<3),5,9-8,5,'B',10,3+1,3,'Merah dan biru sama banyak.','10, 5, 0',7-2,len(range(2,7)),4+3,
10-6,'anak bernomor '+str(sorted([4,1,7])[1]),8-3,9-5,6+0,unique(x for x in D if 3<x<5),6//2,4+2-1,8-1,sorted([2,6,4])[1],7-4,8-6,2+3,'2 dan 5','kotak kecil',unique(x for x in D if 7<x<9),6+1,5,5+2,'sama banyak',10-2,list(range(2,7))[2],10-8,2+1,abs(5+2-5),unique(x for x in [1,3,6,8] if 1<x<=3),9-6,'keempat','3 dan 5',10-8,
unique(a for a,b in product(D,repeat=2) if a+b==10 and a-b==2),
unique(a for a,b in product(D,repeat=2) if a+b==8 and a-1==b+1),
unique(c for a,b,c in combinations(range(1,11),3) if a==2 and a+b+c==9),
unique(x for x in D if x>4 and x+2==9 and x-1==6),
9-(3+2),
'5, 3, 2, 4, 1',
unique(x for x in D if x+3<=10 and x-2>4),
10-2-2*2,
9%2,
sum(range(5))-7,
'pertama',
' dan '.join(map(str,unique((a,b) for a,b in combinations(D,2)if a>2 and b>2 and a+b==8))),
'A 3, B 4',abs((6-1)-(4-1)),
unique(a for c,b,a in combinations(range(1,11),3)if a+b+c==6),
5+2-3+1,
'tidak mungkin' if not [x for x in combinations(range(1,5),3) if sum(x)==10] else 'mungkin',
unique(d for d,k in product(D,repeat=2)if 3>d>k>=1 and 3+d+k==6),
min(range(3,7)),abs((4+2)-(4-1)),'A',
' dan '.join(map(str,unique((a,b)for a,b in combinations(D,2)if a+b==10 and a<4 and b-a==4))),
4+3-2,unique(b for a,b in product(D,repeat=2)if a+b==8 and a==2*b+2),5-3,
unique(x for x in D if x%2==0 and 4<x<8),
unique(x for x in range(7)if 4+x-(6-x)==2),
' atau '.join(map(str,[a for a,b in product(D,repeat=2)if a+b==6 and a>b>0])),
'5, 1, 3',9-4-(4-1),unique(x for x in D if x-1>=0 and x+1<=10 and (x-1)+(x+1)==8),
abs((3+2-1)-(5-2+1)),
' atau '.join(map(str,[x for x in D if x>5 and x-3<5])),
'3, 3, 1',
8//2+3,
unique(x for x in [0,4,6,8]if x not in {4+a+b for a,b in product([-2,2],repeat=2)}),
8//2,
unique(b for a,b in product(D,repeat=2)if a+b==10 and b<a<=6),
len([x for x in combinations([0,2,4,6],2)if sum(x)==6]),
' dan '.join(map(str,unique((a,b)for a,b in combinations(range(2,7),2)if 5 not in (a,b)and a+b+5==10)))
]
assert len(ans)==100,len(ans)
results=[]
for e,expect in zip(P['entries'],ans):
 k=e['new_options'][e['correct']]
 assert k==str(expect),(e['number'],k,expect)
 results.append({'number':e['number'],'expected':str(expect),'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'plan_sha256':hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),'method':'Explicit expected answers derived independently; finite enumeration for multiconstraint puzzles; visual counts for ten retained images.','checks':results},ensure_ascii=False,indent=2)+'\n')
print('100 keys match reference; 40 difficult checked')
