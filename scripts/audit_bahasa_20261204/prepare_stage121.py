"""Seal mixed editorial dispositions with verified audio and retained images."""
from pathlib import Path
from collections import Counter
import csv,json,re,hashlib,shutil
from PIL import Image,ImageChops
H=Path(__file__).resolve().parent;ROOT=H.parents[1];BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204';S=H/'stage-121';S.mkdir(exist_ok=True);assert not(S/'RECEIPT.json').exists()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-02-sd/bank-soal/bahasa-inggris/01-sapaan-dan-ungkapan-sopan';F=ROOT/folder
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv');assert packet['exact_published_matches']==100 and not packet['unmatched_numbers'] and len(set(packet['ids']))==100
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=F/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);rows=list(reader);headers=reader.fieldnames
audio=json.loads((S/'AUDIO.json').read_text());assert audio['story_source_sha256']==sha(H/'en2-01.txt')
qc=json.loads((S/'AUDIO-REVIEW.json').read_text());assert qc['status']=='semantic_review_passed'and qc['clips']==11 and qc['audio_manifest_sha256']==sha(S/'AUDIO.json')
aud={r['number']:r for r in audio['records']};assert len(aud)==11
draft={}
for l in(H/'en2-01.txt').read_text().splitlines():
 v=l.split('|');assert len(v)==7;n,skill,story,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert n not in draft and len(wrongs)==3 and len(set([answer,*wrongs]))==4
 rec=aud.get(n);assert bool(rec)==bool(story)
 if rec:
  h=rec['sha256'];assert rec['story']==story and sha(S/'rekaman'/(h+'.mp3'))==sha(ROOT/'assets/question-audio'/(h+'.mp3'))==sha(F/'rekaman-revisi-20261204'/(h+'.mp3'))==h
  prompt+='\n[SUARA:'+h+']'
 draft[n]=dict(skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why)
retain={}
for l in(H/'en2-01-retain.txt').read_text().splitlines():
 n,note=l.split('|');n=int(n);assert n not in retain and len(note)>30;retain[n]=note
assert len(draft)==44 and len(retain)==56 and not(draft.keys()&retain.keys())and draft.keys()|retain.keys()==set(range(1,101))
entries=[];newrows=[];slots=[];retained=[];media=[]
for n,(r,ident)in enumerate(zip(rows,packet['ids']),1):
 q=qs[ident];assert q['status']=='published'and q['rights_status']=='owned' and len(q['scopes'])==1 and q['scopes'][0]['grade']=='sd_2' and q['scopes'][0]['subject']=='bahasa-inggris'
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip() and bool(names)==bool(q['image_json'])
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1 and r['kesulitan']==('mudah' if n<=30 else 'sedang' if n<=60 else 'sulit')
 nr=r.copy()
 if n in retain:
  e=dict(id=ident,number=n,action='retain',competency='Kurasi sapaan, izin, respons sopan, giliran dan konteks',old=q,new_prompt=q['prompt'],new_options=[o['option_text']for o in q['options']],new_explanation=q['explanation'],correct=correct,keep_image=bool(names),reason=retain[n])
  retained.append(dict(number=n,id=ident,correct=r['kunci'],answer=r['abcd'[correct]],reason=retain[n],original_content_sha256=hashlib.sha256(json.dumps({k:q[k]for k in ['prompt','options','explanation','image_json']},ensure_ascii=False,sort_keys=True).encode()).hexdigest()))
  if names:
   assert len(names)==1
   im=json.loads(q['image_json']);src=F/'gambar'/names[0];private=Path('/www/study-private/lesson-images')/im['storage_key'];assert im['original_name']==names[0] and sha(private)==im['sha256']
   x=Image.open(src).convert('RGB');y=Image.open(private).convert('RGB');assert x.size==y.size and ImageChops.difference(x,y).getbbox() is None
   media.append(dict(number=n,id=ident,source=names[0],source_sha256=sha(src),native_sha256=sha(private),pixels_match=True))
  nr.update(soal=e['new_prompt'],bahasan=e['new_explanation'])
  for c,txt in zip('abcd',e['new_options']):nr[c]=txt
 else:
  assert not names
  a=draft[n];options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
  e=dict(id=ident,number=n,action='revise',competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=False,reason='Kalimat lebih alami, konteks dan giliran yang jelas, pilihan yang sejajar, serta stimulus Inggris lisan yang nyata.')
  nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar='')
  for c,txt in zip('abcd',options):nr[c]=txt
 entries.append(e);newrows.append(nr);slots.append(dict(number=n,difficulty=r['kesulitan'],action=e['action'],image=bool(nr['gambar']),audio=n in aud))
assert len({e['new_prompt']for e in entries})==100 and {m['number']for m in media}=={18,46,67,87}
save(S/'ORDERING.json',dict(source_row_order_retained=True,slots=slots))
save(S/'REVIEW-RETAINED.json',dict(status='editorially_reviewed_no_mutation',count=len(retained),records=retained))
save(S/'MEDIA-RETAINED.json',dict(status='original_image_read_and_native_pixels_matched',count=len(media),records=media,visual='Four scenes clearly show Nia arrives, asks Danu to use his ruler, receives ruler, leaves. #18 greeting, #46 two utterances, #67 exchanged characters, #87 corrected speaker roles.'))
for f in F.iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-121-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='121',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in F.iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(H/'en2-01.txt'),retained_notes_sha256=sha(H/'en2-01-retain.txt'),retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),ordering_sha256=sha(S/'ORDERING.json'),questions=100,audio_manifest_sha256=sha(S/'AUDIO.json'),audio_review_sha256=sha(S/'AUDIO-REVIEW.json'),retained_media_sha256=sha(S/'MEDIA-RETAINED.json'),entries=entries)
save(S/'PLAN.json',plan)
with(S/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(S/'PLAN.json'),questions_read=100,questions_reauthored=44,questions_retained=56,content_and_editorial_readings=True,original_questions_read=100,editorial_passes=2,retained_proof_sha256=sha(S/'REVIEW-RETAINED.json'),
findings='All100 original prompts, options, keys and explanations read. Prior curated items generally valid; 56 retained by specific rationale. 44 revised to trim repetitive framing and long Indonesian meta-commentary, use actual English utterances and natural dialogue, specify ordering and intentions. #78 previously did not establish intended blue book or recipient; now explicit. #61 specifies permission before transfer and gratitude after transfer. #73 and #89 no longer frame text as audio. 11 actual English clips encoded, decoded, automatic transcripts reviewed.',
audio={'manifest_sha256':sha(S/'AUDIO.json'),'review_sha256':sha(S/'AUDIO-REVIEW.json'),'mp3_files':11,'source_and_audio_link_verified':True,'human_listening_claim':False,'recognizer_review':qc},
images={'source_image_references':4,'kept_numbers':[18,46,67,87],'new_numbers':[],'new_source_count':0,'retained_media_sha256':sha(S/'MEDIA-RETAINED.json'),'visual_review':'Original four-scene comic viewed, all four question references match action and actors; native and source pixels identical.','files_deleted':0},
research={'curriculum_path':'docs/kurikulum/kelas-02-sd/bahasa-inggris.md','source':'https://repositori.kemendikdasmen.go.id/33628/1/3.%20Final%20Panduan%20Mata%20Pelajaran%20Bahasa%20Inggris_12_09_2025_Revisi%203.pdf','guide_read':'Earlier stage17 official English guide lines551–577 and918–941: optional Fase A language introduction and oral capacity; Fase B greeting and leave-taking; local semester1 unit01. No separate compulsory Fase A English CP.'},
difficulty_alignment={'status':'reviewed','draft_tiers':'30 direct greeting and polite response;30 contextual response, purpose and inference;40 multi-clause constraints, identities, sequence, correction and ambiguity','source_tags_preserved':True,'source_rows_shuffled':False},
limits=['100 existing questions audited, 44 revised and 56 retained without version change. No new questions.','Four original comic references kept and 11 synthetic English clips added; recognition and semantic verification, not human auditory assessment.','Fase A English optional enrichment; MCQ does not demonstrate speaking production.','Difficulty editorial, not empirical Olympiad calibration.'])
save(S/'REVIEW.json',review)
print(json.dumps({'stage':'121','questions':100,'revised':44,'retained':56,'plan_sha256':sha(S/'PLAN.json')},ensure_ascii=False))
