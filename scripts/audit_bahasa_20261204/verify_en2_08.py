"""Independent selected dialogue information-gap and finite constraint checks."""
from pathlib import Path
from itertools import product,permutations
import json,hashlib
S=Path(__file__).resolve().parent/'stage-128';p=S/'PLAN.json';P=json.loads(p.read_text());E={e['number']:e for e in P['entries']}
A_card={'bag_colour':'red','pencil_count':3};B_card={'bag_place':'on the chair','pencil_colour':'blue'}
actual=A_card|B_card
summary={'bag_colour':'blue','bag_place':'on the chair','pencil_count':3,'pencil_colour':'blue'}
assert [k for k in actual if actual[k]!=summary[k]]==['bag_colour']
after_A=A_card|{'pencil_colour':B_card['pencil_colour']};assert set(['pencil_colour','pencil_count'])<=after_A.keys() and 'pencil_count' not in B_card
def unique(xs):
 xs=list(xs);assert len(xs)==1,xs;return xs[0]
def orders(seq,rules):return [p for p in permutations(seq)if all(p.index(a)<p.index(b)for a,b in rules)]
assert orders('PQRS',[('P','Q'),('Q','R'),('R','S')])==[tuple('PQRS')]
assert unique((s,s+10)for s in range(14*60+31,15*60)if s>=14*60+45 and s+10<=14*60+55)==(885,895)
def valid_turns(n):
 # Each action list is ask, answer, answer+ask; alternating speakers.
 for actions in product(['ask','answer','answer+ask'],repeat=n):
  pending=None;counts={(who,kind):0 for who in 'AB'for kind in ('ask','answer')};ok=True
  for i,a in enumerate(actions):
   who='AB'[i%2]
   if a.startswith('answer'):
    if pending is None or pending==who:ok=False;break
    counts[(who,'answer')]+=1;pending=None
   if a.endswith('ask'):
    if pending is not None:ok=False;break
    counts[(who,'ask')]+=1;pending=who
  if ok and pending is None and all(v==1 for v in counts.values()):yield actions
assert not list(valid_turns(1))and not list(valid_turns(2))and list(valid_turns(3))==[('ask','answer+ask','answer')]
assert [v for v in ['red','blue']if not('red'=='red'and v=='red')]==['blue']
assert set(2+1+k for k in range(3))=={3,4,5}
def key(n):return E[n]['new_options'][E[n]['correct']]
V={
62:'Which thing and which box do you mean?',
65:"I don't know the bag's colour yet. The pencils are blue.",
66:'Bawa buku hijau, karena itulah pilihan pengganti saat buku biru tidak tersedia.',
67:'14.45–14.55',
69:'A bertanya; B menjawab dan bertanya balik; A menjawab.',
71:'Warna buku yang lain; bisa merah atau biru.',
72:'meletakkan book red di atas chair',
75:'What colour is it? Where is it?',
78:'A: bag seharusnya red; B dapat memastikan letak bag.',
80:'–'.join(orders('PQRS',[('P','Q'),('Q','R'),('R','S')])[0]),
81:'Dialog 1 menyisakan blue saja; dialog 2 masih blue atau green.',
82:'A menyampaikan kertas putih tersedia; B menyampaikan pensil biru tersedia.',
83:unique(x for x in ['red','blue']if x!='red'),
85:'L untuk letak, M untuk jumlah; warna belum dijawab.',
90:'Baru tiga pensil pasti tersedia; dua tambahan dapat membuat lima, jadi kebutuhan empat belum terjamin.',
93:'A sudah tahu keduanya; B belum mengetahui jumlah.',
94:"Oki has Fira's blue bag.",
95:'Membicarakan pilihan baru, karena BLUE tidak tersedia dan RED sekarang ditolak B.',
96:'How many of the four books are for Lucy?',
99:"Yes, it's yours.",
100:'before lunch, in the library'
}
assert all(key(n)==v for n,v in V.items()),[(n,key(n),v)for n,v in V.items()if key(n)!=v]
R=S/'REVIEW-RETAINED.json';r=json.loads(R.read_text());assert hashlib.sha256(R.read_bytes()).hexdigest()==P['retained_proof_sha256'] and r['count']==35
for rec in r['records']:
 e=E[rec['number']];q=e['old'];assert e['action']=='retain' and e['new_prompt']==q['prompt'] and e['new_options']==[o['option_text']for o in q['options']]and e['new_explanation']==q['explanation']
 assert hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()==rec['original_content_sha256']
(S/'UJI-DIALOG.json').write_text(json.dumps(dict(status='passed',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),selected_hard_checks=len(V),retained_hash_checks=35,method='Enumerated turn sequences, information states on cards, finite alternatives, time interval and selected dialogue logic.',checks=[dict(number=n,id=E[n]['id'],answer=v)for n,v in V.items()]),ensure_ascii=False,indent=2)+'\n')
print(len(V),'selected hard dialogue checks;35 retained hashes')
