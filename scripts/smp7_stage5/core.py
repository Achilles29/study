from pathlib import Path
import csv,json,hashlib
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
SUBJECTS=['prakarya-budi-daya','prakarya-kerajinan','prakarya-pengolahan','prakarya-rekayasa','matematika-olimpiade','informatika-kompetitif','sains-olimpiade-ipa','sosial-olimpiade-ips','logika-dan-riset']
ROWS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
def destination(s,n):return ROOT/next(r['folder']for r in ROWS if r['kelas']=='kelas-07-smp'and r['mapel']==s and int(r['nomor_materi'])==n)
def gradefolder(s):return 'kelas-07-smp'if s.startswith('prakarya-')else'pengayaan-smp-kelas-07-smp'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
