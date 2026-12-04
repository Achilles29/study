#!/usr/bin/env python3
"""Build a local, non-student-facing listening review page from an ASR report."""
import argparse,csv,html,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
a=argparse.ArgumentParser();a.add_argument('report',type=Path);args=a.parse_args()
reviews=json.loads(args.report.read_text());rows=list(csv.DictReader((P/'draf-piper.csv').open(encoding='utf-8-sig')));records=json.loads((P/'audio-piper-manifest.json').read_text())['records']
assert len(reviews)==len(rows)==len(records)==100
esc=lambda s:html.escape(str(s),quote=True)
parts=['<!doctype html><html lang="id"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Peninjauan audio menyimak kelas 2</title><style>body{font:16px/1.5 system-ui,sans-serif;max-width:850px;margin:2em auto;padding:0 1em;color:#17223b}article{border:1px solid #cbd5e1;border-radius:8px;padding:1em;margin:1em 0}audio{max-width:100%;width:420px}.meta{color:#4a5568}li{margin:.3em 0}</style><h1>Peninjauan audio menyimak — kelas 2</h1><p>Dokumen untuk kurator, bukan tampilan siswa. Dengarkan setiap cerita dan bandingkan dengan naskah, terutama nama tokoh, kata penyangkalan, dan tindakan. Transkripsi otomatis dapat salah; perbedaan tidak selalu berarti rekaman salah, dan kecocokan tidak membuktikan kualitas suara.</p>']
for i,(x,r,rec) in enumerate(zip(reviews,rows,records),1):
 assert (x['level'],x['number'])==(rec['level'],rec['number'])
 changes=''.join('<li>'+esc(y['source'] or '∅')+' → '+esc(y['recognized'] or '∅')+'</li>' for y in x['changes']) or '<li>Tidak ada perbedaan kata yang terdeteksi.</li>'
 options=''.join('<li>'+esc(r[c.lower()])+(' <strong>(kunci)</strong>' if r['kunci']==c else '')+'</li>' for c in 'ABCD')
 question=re.sub(r'\s*\[SUARA:[a-f0-9]{64}\]','',r['soal'])
 parts.append(f'<article><h2>{i}. {esc(x["level"])} {x["number"]}</h2><audio controls preload="none" src="rekaman-piper/{esc(rec["audio_sha256"])}.mp3">Audio tidak dapat diputar.</audio><p><strong>Naskah:</strong> {esc(x["story"])}</p><p><strong>Transkripsi otomatis:</strong> {esc(x["transcript"])}</p><details><summary>Perbedaan kata yang perlu ditinjau (kemiripan {x["similarity"]:.0%})</summary><ul>{changes}</ul></details><p><strong>Soal:</strong> {esc(question)}</p><ol type="A">{options}</ol><p><strong>Pembahasan:</strong> {esc(r["bahasan"])}</p></article>')
parts.append('</html>');(P/'tinjau-audio.html').write_text('\n'.join(parts),encoding='utf-8');print('Halaman tinjauan disiapkan untuk',len(rows),'rekaman.')
