"""Use current live versions, preserve their identity; bounded grade7 foundation mapping."""
from pathlib import Path
import csv,json
from collections import Counter
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
ROWS=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
LIVE={int(q['id']):q for q in json.loads(Path('/root/backups/smp7-stage1-20261129/before.json').read_text())['questions']}
OUT={};USED=set()
def select(target,n,grade,subject,material,numbers=None,per=30,alignment=''):
 r=next(r for r in ROWS if r['kelas']==f'kelas-0{grade}-sd' and r['mapel']==subject and int(r['nomor_materi'])==material);p=ROOT/r['folder'];ids=json.loads((p/'import-receipt.json').read_text())['question_ids'];items=[];counts=Counter()
 for no,ident in enumerate(ids[:60],1):
  q=LIVE[int(ident)];diff={'easy':'mudah','medium':'sedang'}[q['question_difficulty']]
  if numbers and no not in numbers:continue
  if counts[diff]>=per:continue
  assert q['status']=='published'
  if int(ident) in USED:continue
  scope=next(s for s in q['scopes']if s['grade']==f'sd_{grade}'and s['subject']==subject)
  existing={**q,'subject':subject,'grade':f'sd_{grade}','scope_difficulty':scope['difficulty']}
  items.append({'existing':existing,'difficulty':diff,'source':{'kind':'shared_reviewed_foundation','folder':r['folder'],'number':no,'question_id':int(ident),'fingerprint':q['fingerprint'],'content_version':int(q['content_version']),'source_subject':subject,'target_subject':target,'target_grade':'smp_7','target_material':n,'alignment':alignment}});USED.add(int(ident));counts[diff]+=1
 OUT.setdefault(target,{})[str(n)]=items
select('bahasa-indonesia',1,4,'bahasa-indonesia',2,alignment='Prasyarat rincian indrawi dan deskripsi spasial; analisis gaya dan sudut pandang diperdalam pada 40 sulit baru.')
select('bahasa-indonesia',3,4,'bahasa-indonesia',3,alignment='Prasyarat urutan, tujuan dan kejelasan instruksi; prosedur bersyarat diperdalam pada soal baru.')
select('bahasa-indonesia',4,6,'bahasa-indonesia',1,alignment='Prasyarat membaca dua informasi dan pembaruan sumber; verifikasi berita dibahas secara khusus pada soal baru.')
select('bahasa-indonesia',7,5,'bahasa-indonesia',5,alignment='Prasyarat membedakan klaim dan dukungan bukti sebagai dasar teks tanggapan.')
select('bahasa-indonesia',8,6,'bahasa-indonesia',8,alignment='Prasyarat revisi tulisan sesuai tujuan/pembaca; presentasi membaca diperdalam melalui kasus baru.')
select('ipa',2,5,'pengayaan-sains-olimpiade-ipa',1,numbers=list(range(1,11))+list(range(16,21))+list(range(31,36))+list(range(41,51))+list(range(56,61)),alignment='Hanya butir terkait alat, pencatatan pengukuran, perkiraan, batas ukur, panjang dan ketidakpastian.')
select('ipa',1,6,'pengayaan-sains-olimpiade-ipa',1,per=20,alignment='Prasyarat metode, pertanyaan, kontrol dan evaluasi bukti; laboratorium dan keselamatan perlu tambahan baru.')

for target,src in [(4,3),(5,5),(8,6)]:select('ipa',target,6,'pengayaan-sains-olimpiade-ipa',src,alignment={4:'Hubungan populasi, interaksi dan pengendalian variabel ekologi.',5:'Sifat zat, perubahan wujud, pelarutan, pemisahan dan batas sistem.',8:'Hubungan posisi Bumi-Bulan-Matahari, fase, gerhana dan model tata surya.'}[target])
(HERE/'FOUNDATIONS.json').write_text(json.dumps(OUT,ensure_ascii=False,indent=2)+'\n')
for s,units in OUT.items():
 for n,a in units.items():print(s,n,len(a),dict(Counter(q['difficulty']for q in a)))
