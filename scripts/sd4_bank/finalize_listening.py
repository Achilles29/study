"""Freeze the reviewed listening package after current-audio and transcript checks."""
from pathlib import Path
import csv, hashlib, json, re, shutil
from package import ROOT, destination

p = destination('bahasa-indonesia', 5)
assert not (p/'import-receipt.json').exists(), 'Published package is frozen'
sha = lambda b: hashlib.sha256(b).hexdigest()
manifest = json.loads((p/'audio-manifest.json').read_text())
records = manifest['records']
assert len(records) == 20 and len({r['audio_sha256'] for r in records}) == 20
by_case = {r['case']:r for r in records}
recognizers = {}
for model, expected in [('small',20),('medium',10)]:
    data = json.loads((p/f'transkripsi-{model}.json').read_text())
    assert len(data['records']) == expected
    for r in data['records']:
        original = by_case[r['case']]
        assert r['audio_sha256'] == original['audio_sha256']
        assert r['story_sha256'] == original['story_sha256']
        assert r['story'] == original['story'] and r['transcript'].strip()
    recognizers[model] = {'current_recordings':expected,
                          'cases':[r['case'] for r in data['records']]}

rows = list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')))
origins = json.loads((p/'ASAL-BUTIR.json').read_text())
assert len(rows) == len(origins) == 100
for row, origin in zip(rows,origins):
    rec = by_case[origin['case']]
    assert re.findall(r'\[SUARA:([a-f0-9]{64})\]',row['soal']) == [rec['audio_sha256']]
    assert rec['story'] not in row['soal']
    assert len({row[x] for x in 'abcd'}) == 4 and row['kunci'] in 'ABCD'
for rec in records:
    assert sha(rec['story'].encode()) == rec['story_sha256']
    name = rec['audio_sha256']+'.mp3'
    for f in [p/'rekaman'/name, ROOT/'assets/question-audio'/name]:
        assert f.stat().st_size == rec['bytes'] and sha(f.read_bytes()) == rec['audio_sha256']
    assert abs(rec['seconds']-rec['decoded_seconds']) < .3

# Preserve our superseded audio in the existing task backup, away from the review set.
current = {r['audio_sha256']+'.mp3' for r in records}
backup = Path('/root/backups/sd14-reconcile-20261117/sd4-listening-revisions')
for f in (p/'rekaman').glob('*.mp3'):
    if f.name not in current:
        backup.mkdir(parents=True,exist_ok=True)
        shutil.move(str(f),str(backup/f.name))
assert len(list((p/'rekaman').glob('*.mp3'))) == 20

report = {
    'date':'2026-11-17','status':'passed','question_count':100,'recording_count':20,
    'human_auditory_review':False,
    'review_method':'Pembacaan naskah, soal, kunci dan pembahasan; pembandingan semantik transkripsi ASR terhadap paparan asli; pemeriksaan hash, encoding dan decode MP3.',
    'asr':recognizers,
    'critical_facts_reviewed':[
        'Hari, tempat, peran dan aturan lima paparan mudah.',
        'Urutan daftar/bahan, pilihan tempat bersyarat, pengurangan massa wadah, letak buku terbaru dan perbedaan sumber/penyalin.',
        'Perbaikan buku: delapan awal, lima sampul selesai, tiga siap pinjam; dua dari lima masih diperiksa.',
        'Genangan: lokasi berbeda, kedalaman awal belum diketahui; tidak ada klaim selalu lebih cepat.',
        'Jadwal ruang dan urutan kartu, perubahan pilihan bacaan, variabel percobaan bayangan.',
        'Persediaan kartu: 12−4+2+2=12; kembali berbeda dari kartu baru.',
        'Bunyi berhenti/berkumpul/bersiap dibedakan dari aba-aba mulai gerak latihan utama.',
        'Sumber embun dari uap udara; penilaian nyaman dibedakan dari pemeriksaan jalur pada pagi tertentu.'
    ],
    'asr_findings':[
        'Ejaan awla/aula, saptu/Sabtu, masa/massa dan digit/kata bilangan tidak mengubah informasi penentu jawaban.',
        'ASR small menghilangkan kalimat penutup paparan 11 dan membaca tampak sebagai tanpa pada paparan 19. Transkripsi medium memuat kedua bagian tersebut secara utuh; angka, negasi dan hubungan yang menjadi kunci telah dibandingkan.',
        'Ada variasi pengenalan mendampini/mendampingi, perkobaan/percobaan, merengkas/meringkas dan tandas/tanda. Variasi dicatat; skor ASR tidak diperlakukan sebagai jaminan pelafalan sempurna.'
    ],
    'limitation':'Rekaman belum didengarkan oleh peninjau manusia; pemeriksaan akustik dan ASR tidak menggantikan penilaian pendengaran manusia.'
}
(p/'AUDIO-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
review = json.loads((p/'review.json').read_text())
assert review['sha256_csv'] == sha((p/'impor.csv').read_bytes())
review.update(status='siap_impor',semantic_review_completed=True,
              human_auditory_review=False,audio_review='AUDIO-REVIEW.json')
review['coverage_notes'][-1] = '20 rekaman telah diperiksa hash, encoding/decode dan transkripsi ASR small; 10 paparan juga diperiksa dengan ASR medium. Keterbatasan pendengaran manusia dicatat di AUDIO-REVIEW.json.'
review['curation_notes'] = ['Pemeriksaan seluruh 100 soal terhadap isi paparan, kunci, pembahasan dan makna pembatas.',
                           'Istilah petugas perpustakaan diselaraskan; petunjuk berkumpul dibedakan dari mulai gerak latihan utama; sumber dan waktu laporan dipertahankan.']
(p/'review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
md = (p/'SOAL-DAN-PEMBAHASAN.md').read_text()
md = re.sub(r'\[SUARA:([a-f0-9]{64})\]',r'[Putar paparan](rekaman/\1.mp3)',md)
md = md.replace('\n\n','\n\n[Transkrip untuk pemeriksa](TRANSKRIP-PAPARAN.md).\n\n',1)
(p/'SOAL-DAN-PEMBAHASAN.md').write_text(md)
(p/'README.md').write_text('''# Menyimak paparan — kelas 4 SD

1. Paket: 100 soal dengan kunci dan pembahasan, 30 mudah, 30 sedang, 40 sulit. Dua puluh paparan lisan digunakan untuk pertanyaan yang berbeda.
2. [Naskah baca](SOAL-DAN-PEMBAHASAN.md), [CSV impor](impor.csv), [transkrip dan tautan rekaman](TRANSKRIP-PAPARAN.md), [manifest suara](audio-manifest.json), [hasil pemeriksaan](AUDIO-REVIEW.json).
3. Di aplikasi pengguna mendapat pemutar rekaman serta pertanyaan. Transkrip lengkap dipisahkan untuk pemeriksaan.
4. Pemeriksaan meliputi pembacaan soal/kunci, perbandingan isi dengan transkripsi, encoding/decode dan hash. Rekaman belum didengarkan peninjau manusia; ASR tidak menjamin pelafalan sempurna.
5. Acuan kemampuan: [Panduan Bahasa Indonesia 2025, Fase B](https://repositori.kemendikdasmen.go.id/33598/1/4.%20Panduan%20Mata%20Pelajaran%20Bahasa%20Indonesia_16_09_2025_Revisi%203.pdf), khususnya menyimak informasi, gagasan pokok, detail dan urutan paparan lisan. Isi paparan dan soal ditulis untuk paket ini.
6. Suara sintetis: Piper `id_ID-news_tts-medium`, panjang ujaran 1,2; [kartu model](https://huggingface.co/rhasspy/piper-voices/blob/main/id/id_ID/news_tts/medium/MODEL_CARD). Hash model dan berkas dicatat pada manifest; MP3 mono 48 kbps.
''')
print('READY: 100 questions, 20 current recordings; semantic/technical ASR review documented.')
