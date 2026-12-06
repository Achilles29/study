"""Seal the individually authored/re-read English1 material06 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-22';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/06-hewan-dan-benda-sekitar'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(HERE/'en1-06.txt')
assert len(audio['records'])==24
by_number={r['number']:r for r in audio['records']}
assert len(by_number)==24
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
authored=[]
for line in(HERE/'en1-06.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==7
 n,skill,story,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 rec=by_number.get(n);assert bool(rec)==bool(story)
 if rec:
  assert rec['story']==story
  assert sha(stage/'rekaman'/(rec['sha256']+'.mp3'))==rec['sha256']
  prompt=prompt+'\n[SUARA:'+rec['sha256']+']'
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
assert len(packet['ids'])==len(set(packet['ids']))==100 and None not in packet['ids']
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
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
 keep_image=a['number']in range(1,13);assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-22-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='22',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'en1-06.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys, explanations and twelve animal cards examined. Old six/eight patterns repeated same animal clues, often tautological or based on typical animal behavior (fetching ball, chirping, visiting flowers) rather than explicit language. Some cartoon animal faces and bird icons are hard to identify at species level; old small wild bird inference unsupported. All12 visual references retained using clear rabbit, butterfly, fish or broad bird category rather than ambiguous goat/cow/dog/cat face details. New questions also include surrounding objects (bench, kite, ball, basket, stone, leaf, flower, tree, pond), vocabulary, dialogue, names, color, action, position, category, explicit description, correction, possession and limited inference. 24 oral stimuli added, four combined with images.',audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':24,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},images={'source_image_references':12,'kept_numbers':list(range(1,13)),'visual_review':'All12 opened and matched pixelwise. Selected readings: 1 B butterfly, 2 B fish, 3 A butterfly, 4 A rabbit, 5 C butterfly upper yellow wings, 6 D rabbit, 7 B fish/C butterfly, 8 B rabbit, 9 D butterfly blue uppers, 10 A fish, 11 C butterfly yellow/pink, 12 C bird (not species-level claim). Avoid guesses from face icon or imagined actual animal colors. No new images.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','actually_read':'Prior Fase A optional oral introduction lines551–577 and918–924; stage18 describing things contextual vocabulary lines1177–1199 and1202–1254 (Fase C, not a grade1 competence claim). Local semester2 topic2 animals and surrounding objects.','supplementary_source':'https://learnenglishkids.britishcouncil.org/sites/kids/files/filefield_paths/parents-articles-how-to-start-teaching-kids-english-at-home-english-v2.pdf#page=3','supplementary_read':'Early word/phrase topics include familiar animals, toys, colors and common phrases; plus LearnEnglish Kids word-games category list. No questions or images copied.','limits':'Early optional English recognition and comprehension, not zoology or advanced grammar. Challenge based on language and multiple clues, not empirical competition calibration. Speaking remains practical.'},selected_post_reading_corrections={'2':'Use image-specific fish detail after cross-bank prompt collision.','5':'Ask explicit illustrated wing color.','6':'Use image and rabbit word without giving Indonesian identity.','12':'Use broad bird category instead of uncertain species.','14':'Natural picture-card context.','15':'Specify duck bilingual label after cross-bank prompt collision.','32':'Re-record ball after bull error.','45':'Use changed quantity and singular label.','51':'Apply animal/toy classification.','61':'Re-record cat after cap error.','62':'Avoid reversed duplicate distractor.','66':'Use exact card order and color.','81':'Listen to complete corrected directions before drawing.','87':'Use familiar dog vocabulary.','94':'Distinguish general bird category and specific duck label.'},limits=['100 existing questions reviewed and rewritten;24 oral stimuli added;12 original picture references retained.','Question IDs, option IDs, key positions, scopes, status and difficulty retained. Whole bank remains pending.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'22','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
