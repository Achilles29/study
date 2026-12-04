from core import *
from collections import Counter
import re
LIVE={int(q['id']):q for q in json.loads(Path('/root/backups/smp7-stage5-20261130/before.json').read_text())['questions']}
USED={i for i,q in LIVE.items()if any(s['grade']=='smp_7'for s in q['scopes'])}
M={
'matematika-olimpiade':{1:[(6,'matematika',4)],2:[(6,'matematika',1)],3:[(6,'matematika',2)],4:[(5,'matematika',6)],5:[(6,'logika-dan-berpikir-kritis',3)],6:[(6,'matematika',8)],8:[(6,'matematika',3),(6,'matematika',5)]},
'informatika-kompetitif':{1:[(5,'informatika-dan-literasi-digital',4)],2:[(6,'koding-dan-kecerdasan-artifisial-pradasar',1)],3:[(5,'koding-dan-kecerdasan-artifisial-pradasar',2)],4:[(6,'koding-dan-kecerdasan-artifisial-pradasar',2)],5:[(5,'koding-dan-kecerdasan-artifisial-pradasar',3)],6:[(6,'koding-dan-kecerdasan-artifisial-pradasar',3)],7:[(6,'informatika-dan-literasi-digital',5)],8:[(5,'koding-dan-kecerdasan-artifisial-pradasar',1)]},
'sains-olimpiade-ipa':{1:[(5,'pengayaan-sains-olimpiade-ipa',1)],3:[(6,'pengayaan-sains-olimpiade-ipa',3)],4:[(5,'pengayaan-sains-olimpiade-ipa',5)],5:[(6,'pengayaan-sains-olimpiade-ipa',7)],7:[(5,'pengayaan-sains-olimpiade-ipa',8)],8:[(6,'pengayaan-sains-olimpiade-ipa',8)]},
'sosial-olimpiade-ips':{1:[(6,'pengayaan-sosial-olimpiade-ips',1)],2:[(6,'pengayaan-sosial-olimpiade-ips',6)],3:[(6,'pengayaan-sosial-olimpiade-ips',3)],4:[(6,'pengayaan-sosial-olimpiade-ips',2)],5:[(6,'pengayaan-sosial-olimpiade-ips',5)],6:[(6,'pengayaan-sosial-olimpiade-ips',4)],8:[(6,'pengayaan-sosial-olimpiade-ips',8)]},
'logika-dan-riset':{1:[(6,'logika-dan-berpikir-kritis',1)],2:[(5,'logika-dan-berpikir-kritis',1)],3:[(6,'logika-dan-berpikir-kritis',5)],4:[(6,'informatika-dan-literasi-digital',2)],5:[(6,'logika-dan-berpikir-kritis',4)],6:[(6,'logika-dan-berpikir-kritis',6)],7:[(6,'logika-dan-berpikir-kritis',7)],8:[(6,'logika-dan-berpikir-kritis',8)]}}
FILTER={('matematika-olimpiade',5):r'susunan|urutan|lintasan|kombinasi|cara|pasang|pilihan',('matematika-olimpiade',6):r'peluang|koin|dadu|acak|kemungkinan',('informatika-kompetitif',1):r'kode|simbol|representasi|biner|encoding|kompres|format|urutan|pengode',('informatika-kompetitif',3):r'jika|kondisi|cabang|batas|syarat',('informatika-kompetitif',4):r'ulang|loop|putaran|skor|variabel',('sains-olimpiade-ipa',1):r'ukur|teliti|skala|ketidakpastian|satuan|hasil|data',('sains-olimpiade-ipa',5):r'suhu|kalor|panas|dingin|isolator|konduksi'}
OUT={}
for s,chapters in M.items():
 for n,sources in chapters.items():
  a=[];counts=Counter()
  for grade,subject,material in sources:
   row=next(r for r in ROWS if r['kelas']==f'kelas-0{grade}-sd'and r['mapel']==subject and int(r['nomor_materi'])==material);p=ROOT/row['folder'];rec=p/'import-receipt.json'
   if not rec.exists():continue
   for number,ident in enumerate(json.loads(rec.read_text())['question_ids'],1):
    q=LIVE[int(ident)];diff={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
    if int(ident)in USED or counts[diff]>={'mudah':30,'sedang':30,'sulit':20}[diff]or q['status']!='published':continue
    if(s,n)in FILTER and not re.search(FILTER[s,n],q['prompt'],re.I):continue
    scope=next(x for x in q['scopes']if x['grade']==f'sd_{grade}'and x['subject']==subject)
    a.append({'difficulty':diff,'existing':{**q,'scope_difficulty':scope['difficulty']},'source':{'kind':'shared_reviewed_foundation','question_id':int(ident),'content_version':int(q['content_version']),'fingerprint':q['fingerprint'],'folder':row['folder'],'number':number,'source_subject':subject,'target_subject':s,'target_material':n,'alignment':'Prasyarat relevan dipilih dari sumber terkurasi; tetap memerlukan pendalaman Fase D. Pemilihan akhir diperiksa sebelum impor.'}});USED.add(int(ident));counts[diff]+=1
  OUT.setdefault(s,{})[str(n)]=a
  print(s,n,len(a),dict(counts))
save(HERE/'FOUNDATIONS-DRAFT.json',OUT)
