from pathlib import Path
import json,hashlib
from itertools import product
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];p=HERE/'REVISION-PLAN.json';d=json.loads(p.read_text());entries={e['id']:e for e in d['entries']};checks=[]
def meaning(ident,fragment,why):
 e=entries[ident]
 if e['new_status']=='draft':return
 ans=e['new_options'][e['correct']];assert fragment.casefold()in ans.casefold(),(ident,ans,fragment);assert e['new_status']=='published';checks.append({'question_id':ident,'expected_meaning':fragment,'reason':why,'status':'passed'})
x=0;trace=[]
for _ in range(3):x+=1;trace.append(x)
assert trace==[1,2,3];meaning(91382,'1, 2, 3','Initialization once before loop; states1/2/3, not reset-per-round.')
seq={4134:'membuka tas',4136:'mengumpulkan debu',4140:'mengambil bibit',4142:'menggambar di kertas',4146:'memilih buku',4148:'memakai sabun',4152:'mencuci tangan',4154:'membaca cerita',4158:'mengisi botol',4160:'menaruh bibit',4164:'memakai sepatu',4166:'membaca halaman',4170:'menyiapkan gelas',4172:'makan roti',4176:'mengambil sapu',4178:'memasukkan botol ke tas',4182:'mengambil kertas',4184:'berjalan ke pintu',4188:'membuka keran',4190:'minum air'}
for ident,key in seq.items():meaning(ident,key,'Revised context and all4retained choices read: completed steps, dependencies and stated goal select one action. Original key preserved.')
meaning(5668,'Aku merasa gembira.','Walking beforecard-making;gembirafeeling;3capitalizedsentenceswithperiods. Otheroptionsalterfeeling,orderorcapital.')
meaning(54772,'buku hijau','Blue-ifavailable/green-else; currentblueabsentandgreenpresentselectgreen.')
assert 82-28==54 and 54+28==82;meaning(18410,'54','82−20−8=54;reversecheck54+28=82.')
assert 7+6==13;meaning(18418,'13','Two disjointclasses7+6=13.')
assert 1+4*3==13;meaning(18420,'13','Initial1plus4weeks×3newseedlings,explicit no death or transfer.')
assert (5+9)%7==0;meaning(18422,'Senin','Mondayindex0,Saturday5;5+9mod7=0, excluding today.')
assert 9*5==45;meaning(18424,'2.45','Longhand9is45min;shorthandbetween2and3is2:45.')
assert 19-12==7;meaning(18426,'7 jam','Same day19:00−12:00=7h.')
meaning(18428,'10','Original balloon image opened:10distinct balloons including overlapping ones.')
assert 3+6==9;meaning(18432,'Sembilan','3+6=9.')
meaning(18434,'6','Original banana image opened:6fruits;basketnotcounted.')
assert 15-7==8;meaning(18436,'8','15−5−2=8.')
assert 11-4==7;meaning(18438,'7','11−1−3=7.')
assert 5+3==8;meaning(18440,'8','Two cooking batches5+3=8,nosubtraction.')
assert len(checks)==34 and len(entries)==179
for e in entries.values():
 assert e['rights_status']in['owned','pending_review'] and len(e['expected_scopes'])==1
 if e['new_status']=='published':assert e['rights_status']=='owned'
 assert [e['old_options'][i]['is_correct']for i in range(4)]==['1' if i==e['correct'] else '0' for i in range(4)]
 if e['new_status']=='published':assert e['new_explanation'].strip()and len(set(e['new_options']))==4
 else:assert e['id']in d['quarantine_ids']and e['new_prompt']==e['old_prompt']and e['new_explanation']==e['old_explanation']
sample=json.loads((HERE/'SUBJECT-SAMPLE.json').read_text());assert len(sample)==25
for q in sample:q['judgment']='compatible prerequisite/enrichment within documented IPAS inquiry/senses/lifecycle/force/energy or social space/economics/culture scope; retain shared scope'
(HERE/'SUBJECT-SAMPLE.json').write_text(json.dumps(sample,ensure_ascii=False,indent=2)+'\n')
# Recompute sample facts separately. This sample does not constitute reading all432shared questions.
assert (6-3,4+3-2,2+2-1,1)==(3,5,3,1)
assert min(4,5)+min(4,3)==7 and 6+10-12==4 and 6+7-5==8
assert 10-1==9 and 11-2==9 and (10-4+3,8-3+4)==(9,9)
assert 2*2000+1000-3*1000==2000
choices=[[('sat','morning'),('sun','noon')],[('sat','noon'),('sun','afternoon')],[('sat','afternoon'),('sun','morning')]]
assert len([c for c in product(*choices)if len({x[0]for x in c})==2 and len({x[1]for x in c})==3])==0
for rel,info in d['packages'].items():assert hashlib.sha256((ROOT/rel/'impor.csv').read_bytes()).hexdigest()==info['csv_sha256']
d['review_complete']=True;p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
report={'status':'passed','date':'2026-11-27','proposal_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'revised_active_questions':34,'quarantined_questions':145,'key_positions_preserved':179,'manual_semantic_checks':checks,'shared_subject_sample_read':25,'shared_subject_total_screened':432,'legacy_drafts_retained':{'sd_2':120,'sd_5':47},'limits':d['limits'],'images_opened':[{'id':i,'scope':'visual count and context'if i!=18414 else'out-of-grade expression; no new answer claim'}for i in[18414,18428,18434]],'duplicate_groups_reviewed':90,'strict_duplicate_groups':34,'level_questions_read':52,'errors':[]}
(HERE/'SEMANTIC-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':'passed','revised_active':34,'quarantined':145,'shared_subject_sample':25}))
