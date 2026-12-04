from pathlib import Path
import csv,json,hashlib
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ROWS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
SCOPE=json.loads((HERE/'SCOPE.json').read_text());SUBJECTS=list(dict.fromkeys(r['mapel']for r in SCOPE))
CODES={'pendidikan-pancasila':'ppkn','pjok':'penjaskes','informatika':'tik','koding-dan-kecerdasan-artifisial':'koding-ka'}
def destination(s,n):return ROOT/next(r['folder']for r in SCOPE if r['mapel']==s and int(r['nomor_materi'])==n)
def gradefolder(s):return 'pengayaan-smp-kelas-08-smp'if any(r['mapel']==s and r['jalur']=='pengayaan-smp'for r in SCOPE)else'kelas-08-smp'
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
