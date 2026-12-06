"""Separately derived arithmetic and finite reference solutions."""
from pathlib import Path
from itertools import combinations, product, permutations
import hashlib,json
S=Path(__file__).resolve().parent/'stage-12'
P=json.loads((S/'PLAN.json').read_text())
D=range(21)
def only(a):
 a=list(a);assert len(a)==1,a;return a[0]
def expr(t):return f'{t[0]} − {t[1]}'
def fmt(t):return ' dan '.join(map(str,t))
A=[
6-6,4-2,12-0,18-3,8-1,14-4,10+8-10,'2 − 1 = 1',7-5,16-6,
9-4,10-7,11-2,20-4,13-7,expr((10,3)),15-12,12-9,17-1,'Ada 18, diambil 2.',
5-5,14-3,expr(only(t for t in [(9,5),(8,5),(9,4),(7,4)]if t[0]-t[1]==4)),20-15,16-10,'Ya, sisa 8 dan diambil 8.' if 16-8==8 else 'mismatch',11-4,20-9,7-5,'hasil pengurangan',
9-(17-10),6+9,'8 + 8 = 16, bukan 15.' if 8+8!=15 else 'mismatch',18-5-4,'peti kedua' if 14-5<12-2 else 'peti pertama',8+9,16-7,'15 − □ = 4',14-(13-5),14-4+2,
'6 dan 4',17-13,'5 + 7 = 12',20-11,expr(only(t for t in [(17,6),(17,5),(18,6),(20,8)]if t[0]-t[1]==19-8)),15-7,'sama banyak'if 12-3==9 else 'mismatch',16-3-5,min([16,13,14,15],key=lambda x:abs(x-18)),20-8-7,
8+5,13-4-3,(15-4)-(11-4),18-(12-2),max([2,4,6,8]),17-5-9,fmt(only(t for t in [(16,9),(17,9),(12,4),(15,9)]if t[0]-t[1]==7)),expr(only(t for t in [(18,9),(15,5),(17,7),(13,3)]if t[0]-t[1]!=10)),19-13,10-3+5,
only(x for x in D if 13-x==5+x),only(a-c for a,b,c in permutations([4,8,11])if a-b==3 and c<b),min(a+b for a,b in product(D,repeat=2)if 3*a+5*b==19-8),10-(8-2),only(a for a in range(4)if 4*a+2*(3-a)==19-9),
only(b for a,b,c in product(D,repeat=3)if a+b==12 and b+c==11 and a+b+c==17),
sum(b-a==5 for a,b in combinations([2,5,7,9,12],2)),
only(x for x in D if (16-5)-(12-x)==2),
only(a for a,b in product(D,repeat=2)if 4*a+3*b==14 and a+b==min(i+j for i,j in product(D,repeat=2)if 4*i+3*j==14)),
only(a-3 for a,b in product(D,repeat=2)if a+b==17 and a-b==5),
only(b for a,b in combinations([3,6,8,10,13],2)if b-a==5 and a+b<18),
only(12-x for x in range(9)if 12-x+8-x==16),
max(a-b for a,b in permutations([18,15,9,6],2)if 0<a-b<10),
only(('Raka','Iman','Lia')[max(range(3),key=lambda i:t[i])]for t in product(D,repeat=3)if sum(t)==20 and t[0]+t[1]==15 and t[1]+t[2]==11),
17-(9-4),
(19-7)-(16-5-7),
min(sum(x-y for x in [5,6,8])for y in range(6)),
only(x for x in D if 18-x-(2+x)==2),
fmt(only((a,b)for a,b in combinations([2,4,6,7,9],2)if b-a==3 and a+b==15)),
only(abs((a-3)-(b-1))for a,b in product(D,repeat=2)if a+b==16 and a-b==2),
min(sum(x-y for x in [17,13,11])for y in range(12)),
15-4-3,
max(abs(a-b)for a,b,c,d in permutations([2,5,8,11])if abs(a-b)==abs(c-d)),
only(x for x in D if x>=5 and 2*x-5-2==13),
max(18-sum(t)for t in combinations([2,4,5,7],2)if 0<=18-sum(t)<=10),
only(b for a,b,c in product(D,repeat=3)if a-b==3 and b-c==4 and a+c==17),
only(x for x in range(1,4)if (18-4-x)%2==0 and 18-4-x>11),
only(a for a,b in product(D,repeat=2)if a+b==15-3 and b-a==2),
'Tidak, selisih tetap 5.' if {12-x-(7-x)for x in range(8)}=={5} else 'mismatch',
only(b for a,b in product(D,repeat=2)if a+b==18 and a-3==b-7 and a>=3 and b>=7),
only(a for a,b in permutations([2,3,4,5],2)if 11-a==8-b),
only(b for a,b in product(range(1,21),repeat=2)if a==b+2 and a+b==20-8),
only(x for a,b,x in product(D,repeat=3)if a+b==19 and b==a+1 and x<=b and b-x==a-3),
only(c for a,b,c in product(D,repeat=3)if a+b+c==16 and c-b==4 and b-a==3),
sum(4<b-a<8 for a,b in combinations([4,6,9,12,14],2)),
only(set([6,5,7,9])-{17-a-b for a,b in product([4,6],repeat=2)}),
only(a for a,b,c in product(D,repeat=3)if b-a==4 and a-c==3 and b+c==17),
only(x for x in range(10)if 0<(7+x)-(9-x)<=2),
only(a+b for a,b,c in product(D,repeat=3)if b==a+1 and c==b+1 and a+b+c==18),
only(a for a,b in product(D,repeat=2)if a==b-2 and a+b+b==19),
]
assert len(A)==100,len(A)
checks=[]
for e,a in zip(P['entries'],A):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 assert e['new_options'].count(str(a))==1
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Separate reference solutions using arithmetic, comparison, five visual readings, and finite enumeration for constrained choices.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including 40 hard items')
