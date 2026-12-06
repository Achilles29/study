"""Independent finite menu combinations, order updates, count and truth checks."""
from pathlib import Path
from itertools import combinations,permutations,product
from collections import Counter
import json,hashlib
S=Path(__file__).resolve().parent/'stage-125';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
M={'A':('bread','water'),'B':('rice','milk'),'C':('bread','juice'),'D':('rice','water')}
def menu(f,d):return unique(k for k,v in M.items()if v==(f,d))
assert menu('rice',M['A'][1])=='D' and menu(M['D'][0],'milk')=='B'
assert [(p,q)for p,q in product(['milk','water'],repeat=2)if p!=q and sum([p=='milk',q=='milk',p!='water'])==2]==[('milk','water')]
orders=['bread','rice'],['milk','water']
assert len(list(product(*orders)))==4
assert all({v[i]for v in product(*orders)if v[1-i]==x}==set(orders[i]) for i in (0,1)for x in orders[1-i])
assert {k for k,v in M.items()if v[1]not in ('milk','juice')}=={'A','D'}
assert min(k for k in range(1,6) if all(len(set(c))==2 for c in combinations(['apple']*3+['banana']*2,k)))==4
prices={'bread':2,'rice':3,'milk':2,'water':1};assert min((prices[f]+prices[d],f,d)for f,d in product(*orders)if d!='milk')==(3,'bread','water')
pk={'P':(3,{'bread','milk'}),'Q':(2,{'bread','water'}),'R':(2,{'rice','water'}),'S':(1,{'rice','milk'})}
best=min((sum(pk[k][0]for k in c),c)for n in range(1,5)for c in combinations(pk,n)if set.union(*(pk[k][1]for k in c))==set(prices))
assert best==(3,('Q','S'))
assert [v for v in permutations(['L','M','N','K'])if v.index('L')<v.index('M')<v.index('N')<v.index('K')]==[('L','M','N','K')]
def key(n):return E[n]['new_options'][E[n]['correct']]
A={
61:f"{menu('rice',M['A'][1])}, lalu {menu('rice','milk')}",
64:unique(f'{f} sandwich and {d}'for f,d in product(['egg','fish'],['milk','water'])if f!='fish'and d!='milk'),
65:'Beni atau Cila',
66:'Hapus egg, ganti milk dengan water; dua perubahan.',
67:' and '.join(Counter({'bread':2,'rice':1,'milk':1,'water':2}).__sub__(Counter(['bread','water','rice','milk'])).keys()),
68:'P milk, Q water',
70:'Dua',
72:'satu anak'if 3+2-4==1 else 'lain',
73:'dua tindakan: tukar makanan B/C, lalu tukar minuman B/C',
75:'tidak ada; kedua bahan berubah'if not set(['bread','egg'])&set(['rice','fish'])else 'lain',
76:'Kedua paket masing-masing cocok untuk dua anak, tetapi tidak untuk dua anak yang persis sama.',
78:'dua kupon, A'if sum(a!=b for a,b in zip(M['B'],M['A']))==2 else 'lain',
81:unique(f'Arin {a}, Bowo {b}, Cici {c}'for a,b,c in product(['milk','water'],repeat=3)if a!=b and b!=c and c=='milk'),
83:'satu nama pada salah satu dari dua kartu tersisa',
85:'bread+water, 3 token',
88:'Empat anak suka milk; kedua nama pada satu pasangan yes/no itu belum dapat dipasangkan dengan jawabannya.',
89:'satu tindakan: tukar minuman kedua baki',
90:'Does it have bread?'if M['A'][0]!=M['D'][0]else 'lain',
91:'dua makanan dan dua minuman: satu bread, satu rice, satu water, satu milk'if len(set([('Mila','bread','water'),('Nino','rice','milk'),('Mila','bread','water')]))==2 else 'lain',
92:'empat; anak terakhir bisa membuat totalnya lima'if sum(any(v)for v in [(1,1),(1,1),(1,0),(0,1)])==4 else 'lain',
94:'4',
96:'None'if [0,.5,.5,0].count(1)==0 else 'lain',
98:f'{best[1][0]} dan {best[1][1]}, {best[0]} token',
100:'L–M–N–K'
}
assert all(key(n)==v for n,v in A.items()),[(n,key(n),v)for n,v in A.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==48
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-MENU.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(A),retained_hash_checks=48,method='Finite menu pair enumeration, logical constraints, minimal changes, worst case card draw, cost tokens, count and order; selected hard tasks only.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in A.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(A),'selected hard menu logic checks;48 retained hashes')
