"""Seal the individually authored/re-read English1 material05 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-21';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-inggris/05-instruksi-dan-posisi'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
audio=json.loads((stage/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(HERE/'en1-05.txt')
assert len(audio['records'])==28
by_number={r['number']:r for r in audio['records']}
assert len(by_number)==28
qc=json.loads((stage/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed' and qc['audio_manifest_sha256']==sha(stage/'AUDIO.json')
authored=[]
for line in(HERE/'en1-05.txt').read_text().splitlines():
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
 dest=BACK/'stage-21-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='21',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'en1-05.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 old prompts, choices, keys, explanations and twelve position cards examined. All text instructions lacked audio and old six/eight patterns repeat direct commands or single place words. Under the table was also true for a card with object in the box underneath; objects depicted floating above table were called on the table. New items specify under/outside versus in, above versus physically supported on, and use visual matching, direct commands, questions, negation, order, reference, correction, and concrete spatial conditions. 28 oral stimuli added, including four image/audio combinations.',audio={'manifest_sha256':sha(stage/'AUDIO.json'),'review_sha256':sha(stage/'AUDIO-REVIEW.json'),'mp3_files':28,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},images={'source_image_references':12,'kept_numbers':list(range(1,13)),'visual_review':'All12 viewed and matched pixelwise to native. For each group of four (ball/book/bag), cards represent respectively A under/B in box/C next/D above; A in box/B next/C above/D under; A next/B above/C under/D in box; A above/B under/C in box/D next. Revisions distinguish floating above from touching on, and under without box versus in a box under table. No new images.'},research={'curriculum_path':'docs/kurikulum/kelas-01-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','actually_read':'Stage17 lines551–577 and918–924 Fase A optional oral introduction; stage18 lines1137–1168 Fase B contextual place prepositions; stage21 lines1261–1277,1280–1285 and1313–1316 Fase C instructions and sequenced steps. Local semester2 topic1 simple classroom commands/positions, not demanding full later-phase written procedural texts.','limits':'Early optional enrichment, one to three short familiar instructions with contextual action, orientation or picture. No claim multiple-choice measures actual performance or speaking; difficulty editorial.'},selected_post_reading_corrections={'3':'Explicitly exclude box to make under location unique.','4':'Use above not on because picture object floats.','5':'Use image instead of giving translated answer.','6':'Use image rather than redundant positional clue.','7':'Require no box to distinguish two underneath states.','9':'Image essential, avoid answer cue.','36':'Specify then to establish order.','38':'Re-record clear keep book closed.','45':'Match frame of reference with box.','60':'Remove mixed-language typo.','64':'Specify same table without ambiguous it.','67':'Ask inference rather than state derived right position.','69':'Re-record name clear.','77':'Re-record start cue.','81':'Re-record explicit correction.','94':'Explicit referent of it.','95':'Clarify desk belongs to addressed child.'},limits=['100 existing questions reviewed and rewritten; 28 oral stimuli added;12 original picture references retained.','Question IDs, option IDs, key positions, scopes, status and difficulty retained. Whole bank remains pending.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'21','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
