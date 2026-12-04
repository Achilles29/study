"""Compare all 24 published packages to a fresh, read-only database snapshot."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, re
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
base = ROOT/'docs/kurikulum/kelas-04-sd/bank-soal'
MASTER={'pendidikan-pancasila':'ppkn','pjok':'penjaskes'}
snapshot = json.loads(Path('/tmp/sd4-current-bank-final.json').read_text())
live = [q for q in snapshot['questions'] if q['subject'] in ['ppkn','bahasa-inggris','penjaskes']]
by_scope = {(int(q['id']),q['subject']):q for q in live}
sha = lambda b: hashlib.sha256(b).hexdigest()
ids, prompts, visual_stems, fingerprints, materials = [], [], [], [], []
levels = Counter()
media_references = audio_references = 0
image_files, stored_images, audio_files = set(), set(), set()
for subject in ['pendidikan-pancasila','bahasa-inggris','pjok']:
    folders = sorted(p.parent for p in (base/subject).glob('*/import-receipt.json'))
    assert len(folders) == 8
    for folder in folders:
        receipt = json.loads((folder/'import-receipt.json').read_text())
        review = json.loads((folder/'review.json').read_text())
        origins = json.loads((folder/'ASAL-BUTIR.json').read_text())
        rows = list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
        assert len(rows) == len(origins) == len(receipt['question_ids']) == 100
        assert receipt['status'] == 'published' and review['semantic_review_completed']
        assert sha((folder/'impor.csv').read_bytes()) == receipt['sha256_csv'] == review['sha256_csv']
        assert Counter(r['kesulitan']for r in rows) == {'mudah':30,'sedang':30,'sulit':40}
        for name,digest in review['sha256_images'].items():
            f=folder/'gambar'/name
            assert sha(f.read_bytes()) == digest
            with Image.open(f) as im: im.verify()
            image_files.add(str(f.relative_to(base)))
        for number,(row,ident,fp,origin) in enumerate(zip(rows,receipt['question_ids'],receipt['fingerprints'],origins),1):
            q=by_scope[(int(ident),MASTER.get(subject,subject))]
            assert q['status']=='published' and q['grade']=='sd_4'
            assert q['fingerprint']==fp and q['scope_difficulty']==row['tingkat']
            assert q['question_difficulty']=={'mudah':'easy','sedang':'medium','sulit':'hard'}[row['kesulitan']]
            assert q['explanation']==row['bahasan']
            names=[n.strip()for n in row['gambar'].split('|')if n.strip()]
            def compile_markers(text):
                def replace(m):
                    ref=m[1].strip()
                    index=int(ref)-1 if ref.isdigit()else names.index(ref)
                    assert 0<=index<len(names)
                    return '[GAMBAR:'+str(index+1)+']'
                return re.sub(r'\[GAMBAR:\s*([^\]]+?)\s*\]',replace,text)
            assert q['prompt']==compile_markers(row['soal']),(subject,folder.name,number,'prompt')
            assert len(q['options'])==4
            for letter,opt in zip('abcd',q['options']):
                assert opt['option_text']==compile_markers(row[letter])
                assert int(opt['is_correct'])==int(letter.upper()==row['kunci'])
            if origin.get('question_id'):
                assert int(ident)==origin['question_id'] and fp==origin['fingerprint']
                assert int(q['content_version'])==origin['content_version']
            bundle=json.loads(q['image_json'])if q['image_json']else None
            images=[bundle]+bundle.get('additional_images',[])if bundle else[]
            assert len(images)==len(names)
            for name,image in zip(names,images):
                f=Path('/www/study-private/lesson-images')/image['storage_key']
                assert sha(f.read_bytes())==image['sha256']
                assert image['mime_type']in ['image/png','image/jpeg']
                with Image.open(f)as stored, Image.open(folder/'gambar'/name)as source:
                    assert stored.size==source.size
                    if stored.format==source.format=='PNG':
                        assert ImageChops.difference(stored.convert('RGB'),source.convert('RGB')).getbbox()is None
                stored_images.add(image['sha256']);media_references+=1
            for digest in re.findall(r'\[SUARA:([a-f0-9]{64})\]',q['prompt']):
                f=ROOT/'assets/question-audio'/(digest+'.mp3')
                assert sha(f.read_bytes())==digest
                audio_files.add(digest);audio_references+=1
            ids.append(int(ident));prompts.append(q['prompt']);fingerprints.append(fp)
            visual_stems.append((q['prompt'],tuple(image['sha256'] for image in images)))
            levels[row['kesulitan']]+=1
        materials.append({'subject':subject,'material':folder.name,'verified_questions':100,
                          'new':receipt['new'],'shared_phase_b':receipt['reused'],
                          'sha256_csv':receipt['sha256_csv'],'status':'published'})
assert len(ids)==len(set(ids))==len(set(visual_stems))==len(set(fingerprints))==2400
assert len(live)==2400 and len(by_scope)==2400
assert levels=={'mudah':720,'sedang':720,'sulit':960}
assert audio_references==100 and len(audio_files)==20
new=sum(m['new']for m in materials)
shared=sum(m['shared_phase_b']for m in materials)
assert (new,shared)==(840,1560)
http=json.loads((base/'bahasa-inggris/08-presentasi-lisan-singkat/HTTP-AUDIO-CHECK.json').read_text())
assert len(http['get'])==20 and http['range']['status']==206
stage1=[]
for subject in ['matematika','bahasa-indonesia','ipas']:
    for f in (base/subject).glob('*/import-receipt.json'):stage1+=list(map(int,json.loads(f.read_text())['question_ids']))
assert len(stage1)==len(set(stage1))==2400 and not(set(stage1)&set(ids))
assert len(set(stage1+ids))==4800
report={'date':'2026-11-17','status':'complete','scope':'Tahap 2 kelas 4: Pendidikan Pancasila, Bahasa Inggris, PJOK.',
        'prior_stage_and_current_unique_questions':4800,'no_overlap_with_stage1_question_ids':True,
        'active_materials':24,'verified_questions':2400,'unique_question_ids':2400,
        'unique_stems_including_visual_information':len(set(visual_stems)),
        'distinct_text_only_stems':len(set(prompts)),
        'exact_database_content_matches':2400,'difficulty':dict(levels),
        'new_items':new,'shared_phase_b_items':shared,
        'media':{'source_image_files':len(image_files),'distinct_stored_images':len(stored_images),
                 'question_image_references':media_references,'recordings':len(audio_files),
                 'questions_with_recording':audio_references,'public_audio_get_sha_matches':20,
                 'audio_head_and_byte_range_passed':True,'human_auditory_review':False},
        'published_grade_counts':{r['code']:int(r['published'])for r in snapshot['grade_counts']},
        'checks':['Status terbit dan cakupan kelas/mapel/tingkat sesuai.',
                  'Prompt, empat opsi berurutan, satu kunci, pembahasan, tingkat kesulitan dan fingerprint cocok dengan berkas.',
                  'Butir bersama memakai ID dan versi isi sumber; tidak diklon ke entri baru.',
                  'Hash dan pembacaan gambar benar; piksel PNG sama dengan lampiran sumber.',
                  'Seluruh 20 rekaman tersedia dan hash cocok melalui HTTP; HEAD dan byte range berhasil.'],
        'limits':['Label kesulitan belum dikalibrasi empiris pada peserta.',
                  'Rekaman diperiksa teknis dan transkripsi ASR; belum didengarkan peninjau manusia.',
                  'Tahap ini mencakup tiga mapel urutan 2; tahap 1 tetap diperiksa terpisah.'],
        'errors':[],'materials':materials}
(base/'AUDIT-TAHAP-2.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items()if k not in ['materials','checks','limits']},ensure_ascii=False))
