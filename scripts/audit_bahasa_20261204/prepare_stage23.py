"""Seal the individually authored/re-read English1 material07 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-23';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/07-lagu-dan-cerita-bergambar'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(HERE/'en1-07.txt')
assert len(audio['records'])==28
by_number={r['number']:r for r in audio['records']}
assert len(by_number)==28
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
authored=[]
for line in(HERE/'en1-07.txt').read_text().splitlines():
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
 dest=BACK/'stage-23-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='23',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'en1-07.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='Read all 100 previous prompts, four options, keys, explanations, and twelve story-sequence cards. Numerous original prompts ask what happens next from an incomplete story, assume a verse or recording not supplied, or repeat the same pattern with changed nouns. The revisions supply the actual mini-story, written original verse, caption or spoken utterance. Distinguish a caption from an assumption about the stylized icon. Skills include character, object, location, sequence, refrain, main event, dialogue, possession, correction, completing a verse with stated constraints, matching short text to pictures and distinguishing stated and unstated information. 28 oral stimuli added, four with pictures.',audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':28,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},images={'source_image_references':12,'kept_numbers':list(range(1,13)),'visual_review':'All12 cards opened and source/native pixels matched. Caption sequences: plant/water/flower, open/read/put away, wash hands/eat snack/put plate away, take out ball/play/put in bag, see bird/watch it fly/wave goodbye, take pencil/draw star/show picture, find toy/play/put on shelf, hear bell/close book/walk to door, see plant/fill cup/water plant, put on shoes/go outside/come home; first two repeated. Questions use caption, sequence or clear objects instead of assuming that differences in icon color convey a plot. No new images.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','actually_read':'Prior Fase A optional oral introduction lines551–577 and918–924. Local semester2 topic3 songs and picture stories.','supplementary_sources':['https://learnenglishkids.britishcouncil.org/parents/helping-your-child/how-children-learn','https://learnenglishkids.britishcouncil.org/parents/helping-your-child/how-start-teaching-kids-english-home','https://learnenglishkids.britishcouncil.org/parents/helping-your-child/learning-english-through-sharing-rhymes','https://learnenglishkids.britishcouncil.org/parents/helping-your-child/pronunciation-activities'],'supplementary_read':'Short, familiar, varied activities, repeated rhymes, action words, illustrated stories and oral chants. No existing song lyrics, questions or images copied.','limits':'English Fase A optional enrichment. Written verses are original; recordings are spoken word (not melody or singing). Actual singing and speaking practice still needed. Difficulty is editorial, not empirical competition calibration.'},selected_post_reading_corrections={'1':'Provide actual spoken first and second actions, use card caption.','11':'Describe visible flower rather than assume motion/growth shown.','27':'Ask recipient the picture is shown to, not who definitely looked.','33':'Distinguish placed objects and their locations.','54':'Ask explicitly preserved information, not unsupported claims about all preferences.','66':'Natural first-person ending with prior location stated.','69':'Compare wording of place phrases, not infer mutually exclusive actual locations.','76':'Provide all four spoken actions including a pause.','85':'Use question about initial location instead of assuming posture.','90':'Explicit replacement of second sentence.','94':'Wait for entire instruction before drawing.','95':'Correct meaning of has and ownership in explanation.'},limits=['100 existing questions reviewed and rewritten; 28 spoken stimuli added; 12 original picture references retained.','Question IDs, option IDs, key positions, scopes, status and difficulty retained. Whole bank remains pending.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'23','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
