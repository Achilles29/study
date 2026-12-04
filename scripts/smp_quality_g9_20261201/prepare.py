from core import *
from collections import Counter,defaultdict
import re,unicodedata
assert not(HERE/'PUBLISHED.json').exists()
fix={('matematika',n):{'sulit':40}for n in range(1,9)}|{('ipa',n):{'sulit':20}for n in range(1,9)}|{('bahasa-indonesia',1):{'mudah':30,'sedang':30,'sulit':40},('bahasa-indonesia',2):{'mudah':30,'sedang':30},('bahasa-indonesia',3):{'mudah':30},('bahasa-indonesia',5):{'sulit':40},('bahasa-indonesia',6):{'mudah':30,'sedang':30}}
flags=[];seen=defaultdict(list);q8=[q for q in LIVE.values()if any(x['grade']=='smp_8'for x in q['scopes'])]
for q in q8:
 opts=q['options'];issues=[]
 if len(opts)!=4 or sum(int(o['is_correct'])for o in opts)!=1:issues.append('pilihan/kunci')
 if len({o['option_text'].strip()for o in opts})!=4:issues.append('opsi berulang')
 if not q['explanation'].strip():issues.append('pembahasan kosong')
 if re.search(r'\{[A-Za-z_]\w*\}|PLACEHOLDER',q['prompt']):issues.append('placeholder')
 key=' '.join(unicodedata.normalize('NFC',re.sub(r'\[GAMBAR:[^]]+\]','',q['prompt'])).split());seen[key].append(int(q['id']))
 if issues:flags.append(dict(id=int(q['id']),issues=issues))
keep={s:{}for s in SUBJECTS};removed=[];review=[]
for s in SUBJECTS:
 for n in range(1,9):
  folder=parent(8,s,n);ids=json.loads((folder/'import-receipt.json').read_text())['question_ids'];quota=fix.get((s,n),{});done=Counter();items=[]
  for no,i in enumerate(ids,1):
   item=retained(i,8,s,folder,no);d=item['difficulty']
   if done[d]<quota.get(d,0):
    done[d]+=1;q=LIVE[int(i)];action='remove_scope'if len(q['scopes'])>1 else'archive';reason=('Memperdalam penalaran multilangkah pada label sulit.'if s=='matematika'else'Kasus sains perlu lebih spesifik pada konsep dan analisis beberapa bukti.'if s=='ipa'else'Kecocokan jenis teks, kedalaman, dan keterbacaan pada materi tujuan diperbaiki.')
    removed.append(dict(id=int(i),subject=s,material=n,difficulty=d,version=int(q['content_version']),fingerprint=q['fingerprint'],action=action,reason=reason,scope=next(x for x in q['scopes']if x['grade']=='smp_8'and x['subject']==s)))
   else:items.append(item)
  assert dict(done)==quota,(s,n,done,quota);keep[s][str(n)]=items;review.append(dict(subject=s,material=n,old_questions=100,retained=len(items),replacement=len(ids)-len(items),reasons=quota))
assert len(removed)==770
save(HERE/'G8-RETAINED.json',keep);save(HERE/'REPLACEMENT-PLAN.json',removed);save(HERE/'AUDIT-INITIAL.json',dict(grade8_screened=len(q8),priority_semantic_scope=2400,priority_subjects=SUBJECTS,structural_flags=flags,exact_prompt_duplicates=[ids for ids in seen.values()if len(ids)>1],replacement_questions=len(removed),materials=review,scope_note='Penyaringan struktur seluruh kelas8; audit semantik terarah pada tiga prioritas, bukan seluruh16.800 soal dibaca manual. Penggantian kedalaman tidak menyatakan semua kunci sumber lama salah.'))
print('Screened',len(q8),'flags',len(flags),'replacements',len(removed),dict(Counter(x['action']for x in removed)))
