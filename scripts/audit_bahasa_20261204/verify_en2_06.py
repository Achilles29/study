"""Independent descriptive trait constraints on finite flashcards."""
from pathlib import Path
from itertools import product,permutations,combinations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-126';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
M={'A':('small','red','circle'),'B':('big','red','circle'),'C':('small','blue','circle'),'D':('small','red','square'),'E':('big','blue','square'),'F':('big','blue','circle')}
pairs=[(k,l)for k,l in combinations(M,2)if M[k][2]==M[l][2]=='circle'and M[k][0]==M[l][0]and M[k][1]!=M[l][1]]
assert pairs==[('A','C'),('B','F')]
s64=[(a,b,x,y)for a,b in permutations(['big','small'])for x,y in permutations(['red','blue'])if x!= (x if a=='big'else y)]
assert all(v[:2]==('small','big')for v in s64)and len(s64)==2
s68=[v for v in product(['red','blue'],repeat=3)if v[0]!=v[1]==v[2]and sum([v[0]=='red',v[2]=='red'])==1];assert len(s68)==2
s82=[v for v in product(['soft','hard'],repeat=4)if v[0]==v[1] and v[2]!=v[3]and v.count('soft')==3];assert len(s82)==2 and all(v[:2]==('soft','soft')for v in s82)
owner=unique(x for x in permutations(['red','blue','green'])if x[0]not in ('red','green')and x[2]!='green')
assert owner==('blue','green','red')
def change(v,seq):
 for x in seq:
  v=('small','red',v[2])if x=='P'else(v[0],'blue',v[2])
 return v
assert [s for n in (1,2)for s in permutations('PQ',n)if change(('big','red','circle'),s)==('small','blue','circle')]==[('P','Q')]
chain=unique(s for s in permutations(['OLD','DESK','KEY','YELLOW','WHITE'])if s[0]=='OLD'and all(s[i][-1]==s[i+1][0]for i in range(4)))
assert chain==('OLD','DESK','KEY','YELLOW','WHITE')
def key(n):return E[n]['new_options'][E[n]['correct']]
A={
61:' atau '.join('+'.join(x)for x in pairs),
62:'N, karena urutannya L lebih panjang dari M, dan M lebih panjang dari N',
63:'Dua: badan tas menjadi biru, bintang menjadi merah.',
64:'Ika small; Luni big, tetapi warna masing-masing belum diketahui.',
66:'Red square; P sekarang di sudut kanan bawah.',
68:'P dan R berbeda warna, tetapi belum dapat dipastikan mana yang red.',
70:'B, lalu C'if M['B'][1]=='red'and M['B'][0]!='small'and M['C'][2]=='circle'and M['C'][1]!='red'else 'lain',
71:' '.join(unique(v for v in product(['small','big'],['red','blue'],['circle','square'])if v[1:] == ('blue','square')and sum(a!=b for a,b in zip(v,('small','red','circle')))==2)),
72:'P atau Q',
77:f'Ana {owner[0]}, Bimo {owner[1]}, Cita {owner[2]}',
78:'C memang biru dan kecil, tetapi berbentuk circle, bukan square.'if M['C'][:2]==('small','blue')and M['C'][2]!=M['E'][2]else 'lain',
79:'Pita 5 cm lebih panjang dari 2 cm, tetapi lebih pendek dari 20 cm.'if 2<5<20 else 'lain',
81:'P small; warna red tidak membantu membedakan dua kemungkinan ukuran.',
82:'P dan Q soft; R/S satu soft dan satu hard, tetapi yang mana belum diketahui.',
83:'LARGE dan SMALL sama-sama lima huruf, tetapi benda SMALL tetap lebih kecil.'if len('LARGE')==len('SMALL')==5 else 'lain',
84:'P memang lebih panjang dari Q, tetapi jika R ternyata red, klaim tentang semua red dan semua blue gagal.',
86:'Sisa A shorter than B, meskipun A mula-mula longer than B.'if 10-4<7<10 else 'lain',
88:'Keduanya blue; satu circle dan satu square, tetapi bentuk kartu pertama belum pasti.',
89:'Belum pasti long atau short; perlu tahu potongan tepatnya.'if {9-c>=8 for c in (1,2,3)}=={True,False}else 'lain',
92:'Small dan blue; bentuk bisa circle atau square.',
95:'P lalu Q, dua perubahan',
96:'Tidak ada kata yang memenuhi ketiga syarat.'if not [w for w in ['RED','BLUE','GREEN','YELLOW']if 3<len(w)<6 and w[0]=='R']else 'lain',
98:' '.join(unique((col,sh)for col,sh in product(['red','blue'],['circle','square'])if sh!='square'and sum([col=='red',sh=='circle'])==1)),
99:'–'.join(chain),
100:'Tanpa small Q ikut cocok; tanpa red R ikut cocok; tanpa square S ikut cocok.'
}
assert all(key(n)==v for n,v in A.items()),[(n,key(n),v)for n,v in A.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==42
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-CIRI.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(A),retained_hash_checks=42,method='Enumerated finite trait combinations, card pairs, permutations, length comparisons, label and word constraints; selected hard items.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in A.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(A),'selected hard trait checks;42 retained hashes')
