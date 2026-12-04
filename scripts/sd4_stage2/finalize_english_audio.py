"""Freeze current English recordings after technical and semantic transcription review."""
from pathlib import Path
import csv,hashlib,json,re,shutil,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sd4_bank'))
from package import ROOT,destination
p=destination('bahasa-inggris',8);assert not(p/'import-receipt.json').exists()
sha=lambda b:hashlib.sha256(b).hexdigest();m=json.loads((p/'audio-manifest.json').read_text());records=m['records'];assert len(records)==20
by={r['case']:r for r in records};assert len({r['audio_sha256']for r in records})==20
asr={}
for model,n in [('small',20),('medium',10)]:
 data=json.loads((p/f'transkripsi-{model}.json').read_text());assert len(data['records'])==n
 for r in data['records']:
  src=by[r['case']];assert r['audio_sha256']==src['audio_sha256']and r['story_sha256']==src['story_sha256']and r['story']==src['story']
 asr[model]={'recordings':n,'cases':[r['case']for r in data['records']]}
rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));origins=json.loads((p/'ASAL-BUTIR.json').read_text());assert len(rows)==len(origins)==100
for row,origin in zip(rows,origins):
 rec=by[origin['case']];assert re.findall(r'\[SUARA:([a-f0-9]{64})\]',row['soal'])==[rec['audio_sha256']];assert rec['story']not in row['soal']
for r in records:
 assert sha(r['story'].encode())==r['story_sha256']
 for f in [p/'rekaman'/(r['audio_sha256']+'.mp3'),ROOT/'assets/question-audio'/(r['audio_sha256']+'.mp3')]:assert sha(f.read_bytes())==r['audio_sha256']and f.stat().st_size==r['bytes']
 assert abs(r['seconds']-r['decoded_seconds'])<.3
current={r['audio_sha256']+'.mp3'for r in records};backup=Path('/root/backups/sd4-stage2-20261117/audio-revisions')
for f in (p/'rekaman').glob('*.mp3'):
 if f.name not in current:backup.mkdir(exist_ok=True,parents=True);shutil.move(str(f),str(backup/f.name))
assert len(list((p/'rekaman').glob('*.mp3')))==20
review={'date':'2026-11-17','status':'passed','recordings':20,'questions':100,'human_auditory_review':False,
 'method':'Perbandingan semantik seluruh paparan, soal, opsi/kunci dan transkripsi small; sepuluh juga dibandingkan dengan medium. Hash, encoding, decode dan durasi diperiksa.',
 'asr':asr,'findings':['Skrip 2 diperjelas menjadi shelf in my bedroom, 4 menjadi small houses, 7 menjadi one storybook, 16 memakai nama Alex, 19 memakai kalimat konfirmasi terpisah. Rekaman dibuat ulang dan kedua transkripsi mutakhir dibandingkan.','Variasi gray/grey, centimetres/centimeters, ejaan its/it\'s dan kata bilangan/digit tidak mengubah fakta suara. Small sempat membaca bigger sebagai bitter dan menghilangkan akhiran checked; medium menangkap kedua bagian sesuai sumber.','Angka waktu, negasi, rencana hujan, posisi baru/lama, peran Alex/Rose/Tom, tiga kartu siap dari lima serta batas satu foto/satu pemeriksaan dipastikan cocok dengan kunci.'],
 'voice':'Piper en_US-ljspeech-high','length_scale':1.12,
 'model_card':'https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/ljspeech/high/MODEL_CARD',
 'dataset':'https://keithito.com/LJ-Speech-Dataset/','dataset_license':'Public domain, as stated by model card and dataset publisher.',
 'limits':['Belum didengarkan peninjau manusia; ASR dan pembacaan teknis tidak menjamin pelafalan sempurna.','Pilihan ganda menilai pemahaman/penyusunan dan pemilihan respons presentasi; penampilan berbicara murid perlu asesmen langsung.']}
(p/'AUDIO-REVIEW.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
r=json.loads((p/'review.json').read_text());assert r['sha256_csv']==sha((p/'impor.csv').read_bytes());r.update(status='siap_impor',semantic_review_completed=True,human_auditory_review=False,audio_review='AUDIO-REVIEW.json',author_source_sha256=sha((ROOT/'scripts/sd4_stage2/english-08-audio.txt').read_bytes()));r['coverage_notes'][-1]='20 rekaman dibaca ulang teknis dan dibandingkan dengan transkripsi small; 10 juga dengan medium. Keterbatasan pemeriksaan manusia dicatat.';(p/'review.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
md=(p/'SOAL-DAN-PEMBAHASAN.md').read_text();md=re.sub(r'\[SUARA:([a-f0-9]{64})\]',r'[Putar contoh presentasi](rekaman/\1.mp3)',md);md=md.replace('\n\n','\n\n[Transkrip pemeriksa](TRANSKRIP-PAPARAN.md).\n\n',1);(p/'SOAL-DAN-PEMBAHASAN.md').write_text(md)
(p/'README.md').write_text('''# Presentasi lisan singkat — Bahasa Inggris kelas 4

1. 100 soal: 30 mudah, 30 sedang, 40 sulit. Terdapat20contoh presentasi pendek orisinal dengan rekaman.
2. [Naskah soal/kunci/pembahasan](SOAL-DAN-PEMBAHASAN.md), [CSV](impor.csv), [transkrip dan rekaman](TRANSKRIP-PAPARAN.md), [pemeriksaan suara](AUDIO-REVIEW.json), [manifest](audio-manifest.json).
3. Rekaman memakai Piper en_US-ljspeech-high. [Kartu model](https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/ljspeech/high/MODEL_CARD) dan [penerbit dataset](https://keithito.com/LJ-Speech-Dataset/) menyatakan data suara public domain. Skrip paparan ditulis untuk paket ini.
4. Semua20rekaman diperiksa transkripsi dan teknis;10juga dengan model pembanding. Belum ada pemeriksaan dengar manusia. Soal pilihan ganda bukan bukti performa lisan murid.
''')
print('English audio ready:20 current recordings,100 questions,20+10 current ASR checks.')
