"""Seal the individually authored/re-read Pengayaan Logika1 material08 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-72';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/pengayaan-sd/kelas-01-sd/bank-soal/logika-dan-berpikir-kritis/08-mendengar-dan-merevisi-pendapat'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
assert packet['exact_published_matches']==100 and len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());qc=json.loads((stage/'AUDIO-REVIEW.json').read_text())
assert audio['story_source_sha256']==sha(HERE/'lk1-08-audio.tsv') and len(audio['records'])==10
assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json') and qc['transcript_sha256']==sha(stage/'TRANSKRIPSI.json') and len(qc['checks'])==10
by_audio={r['number']:r for r in audio['records']};by_qc={r['number']:r for r in qc['checks']}
authored=[]
ordering=json.loads((stage/'ORDERING.json').read_text());by_number={x['number']:x for x in ordering['slots']}
for line in(HERE/'lk1-08-ordered.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 rec=by_audio.get(n)
 assert bool(rec)==('[AUDIO]' in prompt)
 if rec:
  assert by_qc[n]['correct_answer']==answer and by_qc[n]['sha256']==rec['sha256'] and '[GAMBAR:1]' not in prompt
  for f in [stage/'rekaman'/(rec['sha256']+'.mp3'),ROOT/'assets/question-audio'/(rec['sha256']+'.mp3'),ROOT/folder/'rekaman-revisi-20261204'/(rec['sha256']+'.mp3')]:assert sha(f)==rec['sha256']
  prompt=prompt.replace('[AUDIO]','[SUARA:'+rec['sha256']+']')
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
from PIL import Image,ImageChops
manifest=json.loads((stage/'MEDIA-SOURCE.json').read_text());native=json.loads((stage/'MEDIA-NATIVE.json').read_text());design=json.loads((stage/'MEDIA-DESIGN.json').read_text())
assert manifest['stage']=='72' and manifest['folder']==folder and native['manifest_sha256']==sha(stage/'MEDIA-SOURCE.json')
assert set(manifest['files'])==set(native['files'])=={x['file'] for x in design['cards'].values()}
design['cards']={str(n):dict(design['cards'][str(x['authored_number'])],authored_number=x['authored_number']) for n,x in by_number.items()if str(x['authored_number']) in design['cards']}
assert set(map(int,design['cards']))=={a['number'] for a in authored if '[GAMBAR:1]' in a['prompt']}
for name,h in manifest['files'].items():
 source=ROOT/folder/'gambar'/name;im=native['files'][name];private=Path('/www/study-private/lesson-images')/im['storage_key']
 assert sha(source)==h and sha(private)==im['sha256'] and im['original_name']==name
 x=Image.open(source).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
 assert by_number[a['number']]['difficulty']==r['kesulitan']
 q=qs[ident];assert q['status']=='published'and len(q['scopes'])==1 and q['rights_status']=='owned'
 names=r['gambar'].split('|')if r['gambar']else[]
 if names:
  from PIL import Image,ImageChops
  im=json.loads(q['image_json']);src_img=Image.open(ROOT/folder/'gambar'/names[0]).convert('RGB');native_img=Image.open(Path('/www/study-private/lesson-images')/im['storage_key']).convert('RGB')
  assert src_img.size==native_img.size and ImageChops.difference(src_img,native_img).getbbox() is None
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
 keep_image=False
 new_card=design['cards'].get(str(a['number']));assert bool('[GAMBAR:1]'in a['prompt'])==bool(new_card or keep_image);assert not new_card or new_card['answer']==a['answer']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 if new_card:
  name=new_card['file'];e['new_image']=native['files'][name];e['new_image_source_sha256']=manifest['files'][name]
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=new_card['file'] if new_card else r['gambar'] if keep_image else '')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-72-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='72',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'lk1-08-ordered.txt'),draft_sha256=sha(HERE/'lk1-08.txt'),ordering_sha256=sha(stage/'ORDERING.json'),questions=100,audio_manifest_sha256=sha(stage/'AUDIO.json'),audio_review_sha256=sha(stage/'AUDIO-REVIEW.json'),media_native_sha256=sha(stage/'MEDIA-NATIVE.json'),media_source_sha256=sha(stage/'MEDIA-SOURCE.json'),media_design_sha256=sha(stage/'MEDIA-DESIGN.json'),entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)


review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,
findings='Original often repeats generic listen/check/change responses, absurd alternatives and plant watering/door scenarios even in hard. #3 labels need content verification; #9/25/31/37/44/57/61/69/75/78/81/83/94/95/97/98 soil/watering confounded and not child experiments; #12 revised color not proof actual prior change; #15 blank record not proof no care; #18 wet path not necessarily rain; #28 physical counts and lists can differ; #32 loan status needs verification; #33/63/88 unequal units/origins; #35/54/74/82 unsafe paths excluded; #38/64/100 adult electrical handling; #40 limited sample; #45 differ by time; #46 context-specific evidence; #47/66/90 verify item IDs; #51 record not necessarily photo; #56/87 demonstrate comprehension; #71 proximity not proof of action; #79 faded date uncertain; #84 authorized book repair; #85 consider all constraints; #89 speaker count confound; #96 later timestamp relevant not infallible; #99 negation. Rewrote all100 with actual conversational reasoning, clarifying ambiguous terms, paraphrasing reasons, evidence-specific correction while preserving valid data, counterexamples, scope of claims, sample and date differences, relevant and insufficient evidence, identity verification, choosing not to revise when evidence irrelevant, and actual spoken stimuli. Ten original local TTS clips with machine semantic review and explicit limits; no risky experiments.',
selected_post_reading_corrections_draft_numbers={'2':'Four stars, corrected report.','3':'Audio4 books from3, ASR evidence.','9':'Corrected final yellow, regenerated red context.','14':'Regenerated Nina/Rudi both bird but colors disagree.','15':'Circle 2→3, squares3 retained.','33':'Shift label to prevent overlap with star.','37':'Two completed, Melati working.','40':'Rabu fall4→3.','46':'Clarify whether covered items counted.','49':'Two visible each, hidden total unknown.','52':'Current10.00 four.','55':'Name/title done, image one missing.','57':'Big retained despite color revision.','62':'Corrected converse: no centang not proof unfinished.','64':'Visible right-angle evidence selects Q, actual diagram inspected.','69':'Q wins1&3, P wins2.','71':'ASR 3 of4 choose blocks.','74':'At least3, not total3.','77':'Regenerated Daun/Bunga names for distinguishable audio.','80':'Increase net1 between times, not blame earlier record.','82':'Q now6 vs P5.','86':'Book ID3 verified returned, ID2 unchanged.','87':'Different stick size undermines equality.','90':'One visible blue plus hidden, exact2.','93':'Postpone decoration only.','95':'Equal spans4 despite offset.','100':'Preserve count5, revise color and count of circles.'},
images={'source_image_references':0,'kept_numbers':[],'new_numbers':sorted(map(int,design['cards'])),'new_source_count':25,'media_design_sha256':sha(stage/'MEDIA-DESIGN.json'),'media_source_sha256':sha(stage/'MEDIA-SOURCE.json'),'media_native_sha256':sha(stage/'MEDIA-NATIVE.json'),'visual_review':'No source refs. All 25 original diagrams individually viewed in contact sheets, matched visible shapes, counts, labels, hidden areas, distinct times, table readings, identity and revised claims. Native pixel equality and hashes checked.','cards':design['cards'],'files_deleted':0},
audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':10,'audio_type':'Original Indonesian Piper TTS dialogues and narrated turns, hash verified, ASR compared; no human listening claim','source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},
research={'curriculum_path':'docs/kurikulum/pengayaan-sd/kelas-01-sd/logika-dan-berpikir-kritis.md','official_ipas_guide_2025':'https://repositori.kemendikdasmen.go.id/33599/1/7.%20Final%20Panduan%20Mata%20Pelajaran%20IPAS_12_09_2025_Revisi%203.pdf','guide_read':'Actual IPAS 2025 text lines509–527,560–608 process skills, observation, question, data representation and evaluation; specifically Fase B/C, used only as later developmental progression. Actual earlier downloaded official Bahasa Indonesia Fase A /tmp/study-bindo-panduan.txt lines683–713 on aural conversations, asking and responding politely; math guide Fase A lines704–720 representations and comparisons. Local enrichment unit targets listening, responding, clarifying and revising claims; not a required national separate subject.','limits':'Fictional classroom dialogue and records, not actual accusations or medical advice. TTS machine review only, no human auditory certification. Hard tag editorial reasoning, not national contest calibration. No claim of exhaustive proof of real-world causal effects.'},
difficulty_alignment={'status':'verified','ordering_sha256':sha(stage/'ORDERING.json'),'draft_tiers':'30 concrete comprehension and clarification,30 source/time and revised claims,40 counterexamples, partial evidence, conflicting sources, conditional revision, retaining valid details and multiple constraints','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions reviewed and rewritten; remaining bank pending.','Question IDs, option IDs, key positions, scopes, status and difficulty preserved. 25 original diagrams and 10 original TTS stimuli added.','No previous original or unrelated image files removed.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'72','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
