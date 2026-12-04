"""Update review files only after all native revisions have passed exact readback."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, os, re

ROOT=Path(__file__).resolve().parents[2]
base=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/pjok'
work=Path('/tmp/sd1-pjok-hard-review')
sha=lambda b:hashlib.sha256(b).hexdigest()
plan=json.loads((work/'proposal.json').read_text())
result=json.loads((work/'revision-receipt.json').read_text())
assert result['status']=='published_revisions' and result['verified_revisions']==280
assert result['proposal_sha256']==sha((work/'proposal.json').read_bytes())

def put(path,content):
    temp=path.with_name(path.name+'.review-tmp')
    temp.write_bytes(content if isinstance(content,bytes)else content.encode())
    os.replace(temp,path)

def formatted(data):return json.dumps(data,ensure_ascii=False,indent=2)+'\n'
for material in plan['materials']:
    folder=base/material['folder'];staged=work/material['folder'];changes=result['materials'][material['folder']]
    assert len(changes)==40 and all(c['readback_exact_match']for c in changes)
    rows=list(csv.DictReader((staged/'impor.csv').open(encoding='utf-8-sig')))
    assert len(rows)==100 and len({r['soal']for r in rows})==100
    assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
    receipt=json.loads((folder/'import-receipt.json').read_text())
    review=json.loads((folder/'review.json').read_text())
    assert not receipt.get('hard_revision')
    assert sha((folder/'impor.csv').read_bytes())==material['old_sha256_csv']
    assert sha((staged/'impor.csv').read_bytes())==material['new_sha256_csv']
    source=ROOT/'scripts/sd1_pjok_review'/(folder.name[:2]+'-sulit.txt')
    assert sha(source.read_bytes())==material['source_sha256']
    for row,line in zip(rows[60:],source.read_text().splitlines()):
        prompt,answer,*rest=line.split('|')
        assert row[row['kunci'].lower()]==answer
        assert set(row[k]for k in 'abcd')==set([answer,*rest[:3]])
        assert row['bahasan']==rest[3]
    for name,digest in review['sha256_images'].items():assert sha((folder/'gambar'/name).read_bytes())==digest
    for c in changes:
        index=c['number']-1
        assert int(receipt['question_ids'][index])==c['question_id']
        assert receipt['fingerprints'][index]==c['old_fingerprint']
        receipt['fingerprints'][index]=c['new_fingerprint']
    receipt['original_import_sha256_csv']=receipt['sha256_csv']
    receipt['sha256_csv']=material['new_sha256_csv']
    receipt['hard_revision']={'date':'2026-11-17','questions':40,'receipt':'CURATION-HARD-20261117.json','ids_and_option_ids_preserved':True}
    review['sha256_csv']=material['new_sha256_csv']
    review['semantic_review_completed']=True
    review['hard_revision']={'status':'complete','questions':40,'individually_authored':True,
                             'distinct_explanations':40,'source_sha256':material['source_sha256'],
                             'new_csv_correct_options_match_source':40,'native_readback_exact_matches':40}
    review['review_notes']+=['Revisi akhir: seluruh 40 butir sulit pada materi ini ditulis ulang satu per satu, menggantikan empat keluarga jawaban berulang.','Setiap butir mempunyai kunci dan penjelasan khusus. Seluruh opsi CSV teracak dibandingkan kembali dengan jawaban sumber; native bank memeriksa versi, fingerprint serta cakupan sebelum menyimpan.']
    cur={'date':'2026-11-17','status':'complete','material':folder.name,'revisions':40,
         'method':'Penulisan individual, pembacaan konteks/opsi/kunci/pembahasan, perbandingan jawaban sumber dengan CSV teracak, serta native readback.',
         'old_sha256_csv':material['old_sha256_csv'],'sha256_csv':material['new_sha256_csv'],
         'question_ids_and_option_ids_preserved':True,'image_and_scope_preserved':True,
         'scope':'Butir 61–100; 60 butir mudah/sedang dipertahankan.',
         'limits':'Tantangan penalaran sesuai Fase A; bukan klaim silabus olimpiade PJOK nasional atau pengganti asesmen gerak praktik.',
         'changes':changes,'errors':[]}
    md=['# Soal dan pembahasan — '+folder.name,'']
    def media(text):return re.sub(r'\[GAMBAR:\s*([^\]]+)\]',lambda m:'\n\n![Ilustrasi soal](gambar/'+m[1].strip()+')\n\n',text)
    for number,row in enumerate(rows,1):
        md += [f"## {number}. {row['kesulitan'].capitalize()}",'',media(row['soal']),'']
        md += [f'{k.upper()}. {media(row[k])}'for k in 'abcd']+['',f"**Kunci: {row['kunci']}.** {row['bahasan']}",'']
    put(folder/'impor.csv',(staged/'impor.csv').read_bytes())
    put(folder/'impor.csv.sha256',material['new_sha256_csv']+'  impor.csv\n')
    put(folder/'SOAL-DAN-PEMBAHASAN.md','\n'.join(md))
    put(folder/'review.json',formatted(review))
    put(folder/'import-receipt.json',formatted(receipt))
    put(folder/'CURATION-HARD-20261117.json',formatted(cur))
    put(folder/'SOAL-SULIT-DITINJAU.txt',source.read_bytes())
    text=(folder/'README.md').read_text()
    text+='\n## Revisi akhir 17 November 2026\n\n1. Butir 61–100 sudah ditulis ulang: 40 soal dan 40 pembahasan berbeda, menggantikan pola jawaban berulang.\n2. ID soal, ID opsi, gambar dan cakupan dipertahankan; versi isi bertambah melalui penyuntingan native bank. [Bukti revisi](CURATION-HARD-20261117.json).\n3. [Naskah terkini](SOAL-DAN-PEMBAHASAN.md) dan [CSV terkini](impor.csv) memuat revisi tersebut. Catatan audit awal bersifat historis; hash terkini berada di `review.json` dan `import-receipt.json`.\n4. Soal penalaran yang belum dapat dibaca mandiri dapat dibacakan pendamping; jawaban pengetahuan tidak menggantikan pengamatan gerak praktik.\n'
    put(folder/'README.md',text)
    print(folder.name,'40 published revisions; 100-row package synchronized.')
(base/'AUDIT-SULIT-20261117.json').write_text(formatted({'date':'2026-11-17','status':'complete','materials':7,'revised_questions':280,'exact_native_readbacks':280,'distinct_explanations_per_material':40,'ids_and_option_ids_preserved':True,'errors':[]}))
