"""Independent pattern, equality, and finite constraint verification."""
from pathlib import Path
from itertools import combinations,permutations,product
from collections import Counter
import json,hashlib
S=Path(__file__).resolve().parent/'stage-118';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']};D=range(101)
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def at(cycle,i):return cycle[(i-1)%len(cycle)]
def seq(cycle,n):return [at(cycle,i)for i in range(1,n+1)]
def step(start,incs,n):return start+sum(at(incs,i)for i in range(1,n))
def rev(n):return n%10*10+n//10
def eqpair(xs):
 xs=list(xs);a=xs[0];return sum(a+b==sum(x for x in xs if x not in (a,b))for b in xs[1:])
def twofigures():
 return unique((c,q)for c,q in product(range(21),repeat=2)if c+c+q==20 and c+q==13)
def choices99():
 return sorted({b for a,b,c in permutations(range(1,5),3)if a+b==5 and b+c==7})
assert twofigures()==(7,6)
assert seq([2,4,6,10],4)[:3]==[2,4,6] and step(2,[2],4)==8
assert choices99()==[3,4]
# Derive answers from exact cycles and equations rather than bank option positions.
A={
1:at(['merah','biru'],5),2:at(['pendek','panjang'],5),3:at(['lingkaran','segitiga','persegi'],4),
4:unique(i for i,k in enumerate(['merah','merah','biru','kuning','merah','biru','biru','kuning'],1)if k!=at(['merah','merah','biru','kuning'],i)),
5:at(['hijau','kuning','merah'],6),6:at(['tepuk','tepuk','hentak'],4),7:', '.join(at(['bintang','hati'],i)for i in [5,6]),8:8-3,9:9-5,10:10-6,11:12-2,12:7+4,13:5+2-3,14:10-6,15:f'2 + {8-3-2} = 8 − 3',
16:'4 + 2 dan 5 + 1'if 4+2==5+1 else 'lain',17:'nilai kedua sisi sama'if 3+4==7 else 'lain',18:5-5,19:14-14,20:7+7-4,21:f'kotaknya harus {11-2} karena {11-2} + 2 = 11',22:6+3,23:at(['kecil','kecil','besar'],6),24:at(['putih','hitam','hitam'],5),25:'='if 4+3==5+2 else '<',26:15-5,27:f'1 + {13-3-1} = 13 − 3',28:seq(['biru','biru','merah'],9).count('merah'),29:'9 − 1 = 4 + 4'if 9-1==4+4 else 'lain',30:at(['panjang','pendek','pendek'],5),
31:5+9-7,32:18-(6+5),33:17-4-8,34:f'kurangi menjadi {3+8-8}',35:20-(8+7),36:'Kedua sisi tetap sama'if 9+3+4==10+2+4 else 'lain',37:'Bilangan pertama naik 1 dan bilangan kedua turun 1'if 7+5==8+4 and 8-7==5-4==1 else 'lain',38:unique(x for x in D if x+6==18-x),39:unique(x for x in D if x+5==15-x),40:13-4-2,
41:unique(i for i in [4,5,6,7]if at(['merah','merah','biru'],i)=='biru'),42:', '.join(at(['hijau','kuning','biru'],i)for i in [10,11]),43:at(['tepuk','hentak','hentak','tepuk'],7),44:min(Counter(seq(['lingkaran','segitiga','persegi'],8)).items(),key=lambda kv:kv[1])[0],45:f'{step(3,[2],2)} dan {step(3,[2],4)}',46:step(18,[-3],4),47:step(2,[4],4),48:step(15,[-2],6),49:'9 + 4'if 8+5==9+4 else 'lain',50:16-7+3,51:9+4-5,52:f'{14-2} = {9-2} + 5',53:seq(['lingkaran','lingkaran','segitiga','persegi'],10).count('lingkaran'),54:13-4*3,55:'Salah, karena sisi kiri 12 dan sisi kanan 13'if 8+4!=8+5 else 'lain',56:3+6-2,57:f'Kedua sisi bernilai {19-7}'if 19-7==8+4 else 'lain',58:seq(['segitiga','persegi','persegi'],6).count('persegi'),59:step(0,[5],4),60:2+2+6-4,
61:sum(at(['merah','biru','hijau'],i)=='merah'for i in range(91,101)),
62:seq(['merah','merah','biru'],50).count('biru'),
63:sum(at(['merah','biru'],i)==at(['merah','hijau','kuning'],i)=='merah' for i in range(1,51)),
64:seq(['lingkaran','segitiga','segitiga','persegi'],19).count('segitiga'),
65:sum(at(['merah','hijau','biru'],i)=='hijau'for i in range(10,14)),
66:step(1,[2,3],8),
67:sum((i-1)%3==(i-1)%4==0 for i in range(1,51)),
68:step(2,[1,2],7),
69:'biru'if 37%2 else 'merah',
70:max(n for n in D if seq(['merah','biru','kuning','hijau'],n).count('kuning')==8),
71:unique(b for a,b,c in product(range(21),repeat=3)if a+b==14 and b+c==18 and a+c==16),
72:twofigures()[0]+2*twofigures()[1],
73:len([n for n in range(10,100)if n%10 and n+rev(n)==77 and n>rev(n)]),
74:unique(x+3 for x in D if sum(range(x,x+4))==38),
75:unique(x for x in range(1,100,2)if sum(range(x,x+6,2))==39),
76:unique(a for a in range(3,21)if (20-a+3)-(a-3)==2),
77:'Tidak ada bilangan cacah yang memenuhi'if not [x for x in D if x+5==18-x]else 'Ada',
78:len([x for x in D if x+3<15-x]),
79:len([x for x in range(11)if (x+4)%2==(20-x)%2==0 and x+4>20-x]),
80:3*(unique(x for x in D if 2*x+4==x+11)-2),
81:eqpair([1,2,3,4]),
82:', '.join(map(str,[n for n in range(1,6)if eqpair(x for x in range(1,6)if x!=n)][:-1]))+', atau '+str([n for n in range(1,6)if eqpair(x for x in range(1,6)if x!=n)][-1]),
83:'tidak ada susunan'if not [s for s in permutations(range(1,5))if s[0]+s[1]==s[2]+s[3]==s[0]+s[2]==s[1]+s[3]==5]else 'ada',
84:len([c for c in combinations(range(1,6),3)if sum(c)==9]),
85:min(t for t in range(1,21)if 2*t==5+t),
86:min(t for t in range(1,21)if 3*t==18-sum(at([1,2],i)for i in range(1,t+1))),
87:19-4*(3-1),
88:len([x for x in D if 15<2*x+3<20]),
89:sum(at(['merah','biru'],i)==at(['merah','merah','hijau'],i)=='merah'for i in range(1,50)),
90:max(n for n in D if seq(['merah','merah','biru'],n).count('biru')==16),
91:sum(k in ('merah','hijau')for k in seq(['merah','biru','kuning','hijau'],19)),
92:min(i for i in range(1,101)if at(['merah','biru','hijau'],i)==at(['merah','merah','kuning','biru'],i)=='biru'),
93:unique(n for n in range(1,101)if seq(['merah','biru','biru'],n).count('biru')==5 and at(['merah','biru','biru'],n)=='biru'),
94:(9+11)-10,
95:unique(x for x in D if -6+2*x==2),
96:'Tidak ada'if not [x for x in D if x+3==x+5]else 'Ada',
97:sum(x+2==2+x for x in range(6)),
98:'Tidak dapat dipastikan karena aturan yang berbeda dapat melanjutkannya dengan 8 atau 10',
99:' atau '.join(map(str,choices99()))+'.',
100:len([c for c in combinations(range(1,10),4)if sum(c)==24 and any(a+b==12 and sum(x for x in c if x not in (a,b))==12 for a,b in combinations(c,2))])
}
# Indonesian list formatting in retained item82: "1, 3, atau 5".
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==67
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':67,'revised_verified':33,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent periodic sequence simulation, exact equality/inequality, finite enumeration of distinct cards, grid impossibility, alternating positions and image counts; retained hashes verified.','checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 independent pattern/equality checks including40 difficult,67 retained')
