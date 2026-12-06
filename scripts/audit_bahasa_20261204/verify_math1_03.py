"""Reference solutions to the addition-to-20 problems, including finite searches."""
from pathlib import Path
from itertools import combinations, permutations, product
import hashlib,json
S=Path(__file__).resolve().parent/'stage-11'
P=json.loads((S/'PLAN.json').read_text())
D=range(21)
def only(a):
 a=list(a);assert len(a)==1,a;return a[0]
def fmt(t):return ' dan '.join(map(str,t))
def eq(a,b):return f'{a} + {b}'
pairs=list(combinations([1,3,5,7,9],2))
A=[
0+4,3+7,10+6,5+3,7+1,9-4,8+4,f'{eq(10,4)} = {10+4}',7+7,6+2,
eq(5,8-5),10-7,9+6,6+7,10+10,eq(4,5),4+1,9-3,12+3,2+2,
2+1+3,'jumlah kedua bilangan',12-9,fmt(only(t for t in combinations([3,4,6,7,8],2)if sum(t)==11 and t in [(3,8),(3,7),(4,8),(4,6)] )[::-1]),2+14,'Ya, ada 9 + 7 titik.',13+0,8+7,10+5,14-6,
7-(10-8),only(f'{a} + {b}' for a,b in [(8,4),(7,4),(9,4),(5,6)]if a+b==12),9+5,'Tia' if 7+6>8+4 else 'Beni',5+4+6,17-8,f'{eq(9,7)} = {9+7}',fmt(only(t for t in combinations([6,3,4],2)if sum(t)==10)),4+9-5,18-5,
15-9,fmt(only(t for t in combinations([3,4,6,8],2)if sum(t)==10)),6+8,7+8,'□ + 5 = 12',4+6+7,'B' if 11-6>11-8 else 'A',only(x for x in D if x+x==16),f'isi {18-11}',8-1,
8+5-8,eq(*min([(8,3),(6,7),(5,8),(9,4)],key=sum)),20-4-9,12-7+2,10+8,eq(*only(t for t in [(7,6),(7,5),(8,4),(6,6)]if sum(t)!=3+4+5)),16-6-4-3,8+3,15-4-2,'Keduanya 14.' if 10+4==8+5+1==14 else 'mismatch',
only(a for a,b in product(D,repeat=2)if a+b==15 and b-a==3),
max(sum(t)for t in combinations([1,4,6,7,9],3)if sum(t)<=18),
only(a+b+c for a,b,c in product(D,repeat=3)if b==5 and a+b==11 and b+c==12),
5+5+2,18-5-(5+1),eq(12,9+7-12),
sum(sum(t)>10 for t in combinations([2,5,6,9],2)),
'Semua masuk baris pertama.' if only(x for x in range(4)if 6+x==9+3-x)==3 else 'mismatch',
only(a for a,b in product(range(0,17,2),repeat=2)if a+b==16 and a<8 and 4<=b-a<=6),
only(b for a,b,c in product(D,repeat=3)if a+b+c==15 and b==a+2 and c==b+2),
only(x for x in [2,5,7,9]if 11-x in [2,5,7,9] and 14-x in [2,5,7,9] and x!=11-x and x!=14-x),
only(x for x in range(8)if 7-x==3+x),
only(a+b+c for a,b,c in product(D,repeat=3)if a+b==13 and b+c==11 and a==c+2 and c==4),
min(sum(t)for t in combinations([2,3,5,6,8],3)if sum(t)>=14),
only(d for a,b,c,d in permutations([2,4,6,7])if a+b==9 and b+c==11),
min(a+b for a,b in product(range(8),repeat=2)if 4+2*a+5*b==15),
only(6+x for x in D if 8+x+6+x==20),
only(a for a,b,c in product(D,repeat=3)if len({a,b,c})==3 and a+b==12 and a+c==13 and b+c==11),
only(t.count(5) for t in set(tuple(sorted(t))for t in product([2,5],repeat=3)if 4+sum(t)==13)),
only(a for a,b in product(D,repeat=2)if 3+a==6+b and 3+a+6+b==16),
fmt(only(t for t in combinations(range(1,10),2)if sum(t)==15 and (t[0]+5==13 or t[1]+5==13))),
'A 10, B 6' if only((a,b)for a,b in [(7+4-1,5+1),(7-1,5+4+1)]if a==10)==(10,6)else 'mismatch',
fmt(only(t for t in combinations([2,4,5,8,9],2)if 12<sum(t)<16 and 2 not in t and (t[0]+2==10 or t[1]+2==10))),
only(a+(a+1)+(a+2)for a in D if a+1+a+2==13),
max(sum(t)+3 for t in combinations([4,6,9],2)if sum(t)+3<=18),
only(b for a,b in product(D,repeat=2)if a+b==14 and b>=2 and a+2-(b-2)==4),
only(x for x in [4,5,6]if 3+x==sum([a for a in [4,5,6]if a!=x])),
only(b for a,b in product(range(6),repeat=2)if a+b==5 and 5+a==4+b+2),
'Pasangannya harus 10.' if 17-7==10 else 'mismatch',
only(a for a,b,c in permutations([3,5,8])if b==3 and a+b>b+c),
only(only(set([1,3,5,7,9])-set(p)-set(q))for p in pairs for q in pairs if sum(p)==10 and sum(q)==12 and not set(p)&set(q)),
only(b for a,b in product(D,repeat=2)if 5+a+b==17 and b==a+2),
'Tidak dapat memenuhi kedua syarat.' if not [(a,b,c)for a,b,c in [(7,6,7),(4,9,7),(4,6,10)]if a>b and len({a,b,c})==3]else 'mismatch',
7+(12-7)+(13-7),
'Tidak, jumlah kedua kotak menjadi 11.' if not [a for a in range(4)if 3+a==5+3-a]else 'mismatch',
min(x for x in D if 2+x>7),
sum(sum(t)%2==0 and sum(t)>8 for t in combinations([2,3,6,8],2)),
only(a for a,b,c in product(D,repeat=3)if a+b+c==20 and a==b and c==a+2),
'kartu tengah' if only(x for x in only(t for t in combinations(D,3)if sum(t)==12 and t[1]==t[0]+1 and t[2]==t[1]+1)if 12+x==16)==4 else 'mismatch',
only(x for x in range(8)if 5+x==8+7-x+2)
]
assert len(A)==100,len(A)
checks=[]
for e,a in zip(P['entries'],A):
 assert e['new_options'][e['correct']]==str(a),(e['number'],e['new_options'][e['correct']],a)
 assert e['new_options'].count(str(a))==1
 checks.append(dict(number=e['number'],expected=str(a),key_match=True))
report=dict(status='passed',count=100,hard_count=40,plan_sha256=hashlib.sha256((S/'PLAN.json').read_bytes()).hexdigest(),method='Separately derived reference solutions; arithmetic, equality, fourteen visual readings and finite enumeration for constrained choices.',checks=checks)
(S/'UJI-MATEMATIKA.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('100 reference keys match, including 40 hard items')
