"""Seal the individually authored/re-read BI1 material03 revisions, no DB writes."""
from pathlib import Path
from collections import Counter
import json,csv,re,hashlib,shutil
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
BACK=Path('/root/backups/audit-bahasa-20261204');OUT=ROOT/'docs/kurikulum/audit-bahasa-20261204'
stage=HERE/'stage-04';stage.mkdir(exist_ok=True)
assert not(stage/'RECEIPT.json').exists(),'Published batch frozen'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
folder='docs/kurikulum/kelas-01-sd/bank-soal/bahasa-indonesia/03-bunyi-huruf-dan-suku-kata'
packet=next(p for p in json.loads((OUT/'ANTRIAN-PAKET.json').read_text())if p['csv']==folder+'/impor.csv')
qs={int(q['id']):q for q in json.loads((BACK/'bank.json').read_text())['questions']}
path=ROOT/folder/'impor.csv';assert sha(path)==packet['csv_sha256']
with path.open(encoding='utf-8-sig',newline='')as f:reader=csv.DictReader(f);headers=reader.fieldnames;rows=list(reader)
authored=[]
for line in(HERE/'bi1-03.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 v=line.split('|');assert len(v)==6
 n,skill,prompt,answer,wrong,why=v;n=int(n);wrongs=wrong.split('~');assert len(wrongs)==3
 authored.append(dict(number=n,skill=skill,prompt=prompt.replace('\\n','\n'),answer=answer,wrong=wrongs,explanation=why))
assert [a['number']for a in authored]==list(range(1,101))
assert len({a['prompt']for a in authored})==100
entries=[];newrows=[]
for a,r,ident in zip(authored,rows,packet['ids']):
 q=qs[ident];assert q['status']=='published'and len(q['scopes'])==1 and q['rights_status']=='owned'
 names=r['gambar'].split('|')if r['gambar']else[]
 canonical=lambda t:re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'[GAMBAR:'+str(int(m[1])if m[1].strip().isdigit()else names.index(m[1].strip())+1)+']',t.strip())
 assert q['prompt']==canonical(r['soal'])and q['explanation']==r['bahasan'].strip()
 assert [o['option_text']for o in q['options']]==[canonical(r[c])for c in'abcd']
 correct='ABCD'.index(r['kunci']);assert int(q['options'][correct]['is_correct'])==1
 options=a['wrong'].copy();options.insert(correct,a['answer']);assert len(set(options))==4
 keep_image=a['number']in[];assert bool('[GAMBAR:1]'in a['prompt'])==keep_image
 assert not keep_image or q['image_json']
 e=dict(id=ident,number=a['number'],competency=a['skill'],old=q,new_prompt=a['prompt'],new_options=options,new_explanation=a['explanation'],correct=correct,keep_image=keep_image,reason='Rancang ulang soal monoton; variasikan kompetensi dan konteks, benahi pengecoh serta kunci, hilangkan konteks/gambar tidak cocok.')
 entries.append(e)
 nr=r.copy();nr.update(soal=a['prompt'],bahasan=a['explanation'],gambar=r['gambar']if keep_image else'')
 for c,text in zip('abcd',options):nr[c]=text
 newrows.append(nr)
assert Counter(r['kesulitan']for r in rows)==Counter(r['kesulitan']for r in newrows)
for f in (ROOT/folder).iterdir():
 if not f.is_file():continue
 dest=BACK/'stage-04-files'/f.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():assert sha(dest)==sha(f)
 else:shutil.copyfile(f,dest);dest.chmod(0o600)
plan=dict(stage='04',folder=folder,headers=headers,source_csv_sha256=sha(path),source_files={p.name:sha(p)for p in(ROOT/folder).iterdir()if p.is_file()},baseline_sha256=sha(BACK/'bank.json'),authored_sha256=sha(HERE/'bi1-03.txt'),questions=100,entries=entries)
save(stage/'PLAN.json',plan)
with(stage/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(newrows)
review=dict(status='reviewed_with_limits',plan_sha256=sha(stage/'PLAN.json'),questions_read=100,questions_reauthored=100,content_and_editorial_readings=True,original_review_extent='All100 original prompts/options/keys/explanations read; all100 replacements read.',selected_post_reading_corrections={'54':'Tambah beberapa syarat posisi agar bukan sekadar menyalin ejaan lengkap.','63':'Ubah hasil akhir menjadi kata jari yang familier.','65':'Gunakan rangkaian kapal→kapa→kata dan sebut hasil antara sebagai tulisan.','72':'Betulkan pilihan pembalikan: upsa harus menukar s/a untuk menjadi upas; cocokkan penjelasan.','86':'Gunakan paku→saku→suku agar hasil akhir familier.','87':'Jelaskan Rita sebagai nama orang.','88':'Gunakan satu sebagai hasil akhir yang familier.'},images={'source_image_references':0,'new_images':0,'reason':'Fokus kartu huruf/suku ditampilkan langsung sebagai teks, tanpa ilustrasi dekoratif.','files_deleted':0},research={'curriculum_url':'https://kurikulum.kemendikdasmen.go.id/file/panduan/dokumen/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf','pdf_sha256':sha(BACK/'rujukan-bahasa.pdf'),'actually_read':'PDF extracted lines683–729 and local class1 semester1 topic3. EYD V vowel page lines57–73 and word breaking section1 lines90–156 read. Use CV/basic words, not advanced affix exceptions.','other_primary_urls':['https://ejaan.kemendikdasmen.go.id/eyd/penggunaan-huruf/huruf-vokal/','https://ejaan.kemendikdasmen.go.id/eyd/penulisan-kata/pemenggalan-kata/'],'limits':'No phonetic e-pronunciation distinctions or formal phoneme counting; constructed strings explicitly called tulisan, not taught as vocabulary. No empirical Olympiad calibration.'},limits=['One additional material manually reauthored/re-read; the rest of the bank remains in the review queue.','Hard difficulty is editorial letter/syllable reasoning with multiple constraints, not empirical Olympiad certification.','Question IDs, option IDs, key positions, scopes, status and difficulty tags preserved. No media changes.'])
save(stage/'REVIEW.json',review)
print(json.dumps({'stage':'04','questions':100,'source_difficulty':dict(Counter(r['kesulitan']for r in rows)),'plan_sha256':sha(stage/'PLAN.json')},ensure_ascii=False))
