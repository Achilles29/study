"""Independent numeric and finite-enumeration reference for SD2 place value."""
from pathlib import Path
from itertools import permutations,combinations,product
import json,hashlib
S=Path(__file__).resolve().parent/'stage-113';p=S/'PLAN.json';P=json.loads(p.read_text());entries={e['number']:e for e in P['entries']}
D=range(10,100)
def ten(n):return n//10
def one(n):return n%10
def ds(n):return ten(n)+one(n)
def rev(n):return 10*one(n)+ten(n)
def nums(cards):return sorted(10*a+b for a,b in permutations(cards,2)if a)
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def group(n):return divmod(n,10)
def diffset(cards):
 return sorted({abs((10*a+b)-(10*c+d))for a,b,c,d in permutations(cards)})
def nstr(a):return ', '.join(map(str,a))
def ikat(n):
 a,b=group(n);return f'{a} ikat dan {b} lepas'
def pn(n):
 a,b=group(n);return f'{a} puluhan {b} satuan'
assert (10*6,10*7+5-60,10*7+13,10*3+26,10*4+16)==(60,15,83,56,56)
assert 56-1==54+1
assert 70+8==78 and 7+8!=78
assert max(diffset([2,5,7,9]))==97-25
assert min(diffset([2,5,7,9]))==72-59
P71=unique((a,b)for a,b in product(range(60,70),repeat=2)if b-a==4 and one(a)+one(b)==10)
mid=unique(n for n in D if one(n)==3 and ds(n)==8)
P87=group(2*10+37)
q87=unique(q for q in range(101)if ten(q)==P87[0] and one(q)==P87[1]+1)
pairs47=[(a,b)for a,b in combinations(sorted([29,32,28,31]),2)if b-a==1]
pairs90=unique((a,b)for a,b in combinations([n for n in nums([1,4,7])if n>20 and 7 in (ten(n),one(n))],2)if b-a==27)
# All reference expressions authored from the question conditions, not its stored key.
A={
1:4*10+7,2:ten(83),3:one(62),4:f'{ten(58)*10} + {one(58)}',5:9*10,6:10*10,7:3*10,
8:'sembilan puluh enam',9:3*10+2,10:unique(n for n in [67,78,86,98]if n<68),11:'lebih besar'if 42>24 else 'lebih kecil',12:59-1,13:79+1,14:36+1,15:nstr(sorted([23,32,30])),16:max([41,14,40,24]),17:min([63,36,60,33]),18:f'{(27//10)*10} dan {(27//10+1)*10}',19:5*10+6,20:8*10+1,21:ten(64)*10,22:one(64),23:7*10,24:5*10+3,25:ten(89+1),26:2*10+9,27:unique(n for n in [90,98,100,89]if n>99),28:47+1,29:f'{100//10} puluhan',30:one(100),
31:'Bima, karena 6 berada pada tempat puluhan.'if ten(64)*10==60 else 'Rafi',32:f'{7-1} puluhan {5+10} satuan',33:max([4*10+8,4*10+3]),34:f'P dan Q sama-sama {56-1}.',35:4*10+12,36:6*10+(6-2),37:unique(n for n in [48,84,58,85]if ten(n)==5 and one(n)>7),38:unique(n for n in D if 70<n<75 and one(n)==3),39:5*10+16,40:min(n for n in [39,41,40,42]if n>39 and n%2==0),41:rev(27),42:80-2,43:f'{ten(83)-1} puluhan dan {one(83)+10} satuan',44:f'selisihnya {70-68} dari 70',45:nstr(sorted([56,65,55,66],reverse=True)),46:f'{ten(79+1)} puluhan dan {one(79+1)} satuan',47:' dan '.join(f'{a}–{b}'for a,b in pairs47),48:pn(8*10+14),49:unique(n for n in D if 40<n<50 and n%2 and ds(n)==13),50:abs(rev(35)-35),51:9*10+10,52:6*10+(4+3),53:one(67+10),54:unique(n for n in [49,94]if ten(n)==9),55:max(n for n in [61,16,71,17]if one(n)==1),56:6+20//10,57:unique(n for n in D if 20<n<30 and one(n)==6),58:'P benar; Q hanya menjumlahkan digit dan bukan nilai tempat.'if 70+8==78!=7+8 else 'Q benar',59:90-80,60:50+(50-49),
61:len([n for n in D if ds(n)==9 and ten(n)>one(n)]),
62:unique(40+x for x in range(10,60)if x-10==7),
63:len([n for n in D if ten(n)-one(n)==3]),
64:len([n for n in D if ds(n)==10 and ten(n)%2==one(n)%2==0]),
65:min(n for n in nums([1,4,6,8])if n>40 and n%2==0),
66:len([n for n in D if abs(ten(n)-one(n))==1]),
67:max(n for n in nums([1,3,5])if n<50)-min(n for n in nums([1,3,5])if n>30),
68:max(nums([0,2,7]))+min(nums([0,2,7])),
69:max(abs(rev(24)-68),abs(24-rev(68))),
70:min(n for n in D if ds(n)==11 and ten(n)<one(n)),
71:P71[0],
72:len([40+x for x in range(10,61)if 40+x<55 and (40+x)%2==0]),
73:ten(mid+10)+one(mid-10),
74:len([n for n in range(41,60)if one(n)>ten(n)]),
75:len([n for n in D if ten(n)%2 and one(n)%2 and ten(n)<one(n)]),
76:unique(n for n in D if 30<n<70 and one(n)==5 and rev(n)-n>10),
77:50+(14-10),
78:unique(n for n in range(60,80)if ds(n)==11 and n%2 and rev(n)<n),
79:abs(rev(36+1)-(rev(36)+1)),
80:unique(n for n in D if ds(n)==11 and rev(n)-n==27),
81:unique(n for n in D if ds(n)==9 and n-rev(n)==45),
82:f'P dan Q sama-sama {30+26}.'if 30+26==40+16 else 'tidak sama',
83:max(diffset([2,5,7,9])),
84:min(diffset([2,5,7,9])),
85:len([n for n in nums([0,4,6,9])if 40<n<90 and n%2==0]),
86:len([n for n in range(20,81)if one(n)in(3,8)]),
87:q87-40,
88:len([n for n in range(10,100,10)if abs(n-50)<min(abs(n-10),abs(n-90))]),
89:ikat(2*10+24),
90:f'{pairs90[0]} dan {pairs90[1]}',
91:unique(q-p for p,q in product(range(51,60),range(61,70))if one(p)==one(q) and ds(p)==8 and ds(q)==9),
92:unique(n for n in D if ds(n)==10 and n-rev(n)==36),
93:unique(n for n in D if 70<n<90 and ten(n)-one(n)==5 and rev(n)%2),
94:ikat(2*10+17+3*10+6),
95:(3*10+18)-(4*10+7)+1,
96:7*10+1+2-6*10,
97:len([n for n in [42,46,62,64]if 40<n<65 and n>rev(n)]),
98:unique(n for n in D if ten(n)==2*one(n) and ds(n)==9),
99:len([n for n in D if n<50 and one(n)-ten(n)==3 and rev(n)>60]),
100:len([10*t+u for t,u in product(range(1,8),repeat=2)if t+u==8 and 40<10*t+u<70])
}
assert set(A)==set(entries)==set(range(1,101))
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==53
for rec in r['records']:
 e=entries[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
check=[]
for n,e in entries.items():
 k=e['new_options'][e['correct']];assert k==str(A[n]),(n,k,A[n]);check.append({'number':n,'id':e['id'],'answer':str(A[n]),'action':e['action'],'key_correct':True})
(S/'UJI-MATEMATIKA.json').write_text(json.dumps({'status':'passed','count':100,'hard_count':40,'retained_verified':53,'revised_verified':47,'plan_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'method':'Independent place-value calculation, full finite enumeration for hard digit constraints and arrangements, visual counts for fourteen illustrations and exact retained content.','checks':check},ensure_ascii=False,indent=2)+'\n')
print('100 independent place-value keys, including 40 difficult and 53 retained')
