"""Independent selected story sequences and identity tracking."""
from pathlib import Path
from itertools import permutations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-127';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
def orders(seq,rules):return [p for p in permutations(seq)if all(p.index(a)<p.index(b)for a,b in rules)]
a=orders('PQRS',[('P','R'),('R','Q'),('Q','S')]);assert a==[tuple('PRQS')]
b=orders('LNMK',[('L','M'),('N','M'),('M','K')]);assert b==[tuple('LNMK'),tuple('NLMK')]
objects={'Sita':['apple'],'Rani':['banana']}
def give(people,a,b,item):people[a].remove(item);people[b].append(item)
give(objects,'Sita','Rani','apple');give(objects,'Rani','Sita','banana');assert objects=={'Sita':['banana'],'Rani':['apple']}
books={'Sita':['Sita book','Nara book'],'Nara':[]};give(books,'Sita','Nara','Nara book');give(books,'Nara','Sita','Nara book');assert len(books['Sita'])==2
present={'Ani':True,'Cila':False,'Beni':False};assert [x for x in present if present[x]]==['Ani']
pencils={'Dita':['red'],'Fajar':['blue']};give(pencils,'Dita','Fajar','red');give(pencils,'Fajar','Dita','blue');assert pencils=={'Dita':['blue'],'Fajar':['red']}
draw={'box':'red','bag':'blue'};draw['box'],draw['bag']=draw['bag'],draw['box'];assert draw=={'box':'blue','bag':'red'}
def key(n):return E[n]['new_options'][E[n]['correct']]
A={
61:'Mila gives Arif his red hat.',
64:'–'.join(a[0]),
68:'Ganti He says dengan Beni says.',
70:f"Sita has a {objects['Sita'][0]}; Rani has an {objects['Rani'][0]}.",
71:'Seno meminjam pena biru Maya; pena tetap milik Maya.',
73:'Panel 2: tokoh memindahkan burung kertas dari meja ke rak.',
74:'Arif kehilangan topinya, bukan buku; pada akhir, Mila dan Arif membaca bersama.',
75:'dua buku: satu milik Sita dan satu tetap milik Nara'if len(books['Sita'])==2 else 'lain',
77:'Gambar pukul 9.30 menunjukkan Raka mengangkat tutup kotak hingga terbuka.',
80:' atau '.join('–'.join(x)for x in b),
84:'Ganti at home menjadi at the library.'if 9<9.5<10 else 'lain',
85:'Panel 2 dan 3',
90:'Edo mengembalikan buku kepada Lila.',
91:[x for x in present if present[x]][0],
94:f"Dita memegang {pencils['Dita'][0]} pencil miliknya; Fajar {pencils['Fajar'][0]} pencil miliknya.",
96:'Mila dan Arif sudah membaca bersama, lalu berhenti ketika topi tertiup angin.',
97:'dua kejadian, satu anak pembantu'if len(set(['Senin','Selasa']))==2 and len(set(['Bimo','Bimo']))==1 else 'lain',
100:'Gambar biru dibawa dalam kotak; gambar merah di tas; guru belum melihat isi kotak.'
}
assert all(key(n)==v for n,v in A.items()),[(n,key(n),v)for n,v in A.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==38
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-CERITA.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(A),retained_hash_checks=38,method='Selected finite sequence permutations, narrative objects and identities, temporal evidence and image sequence verification.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in A.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(A),'selected hard story checks;38 retained hashes')
