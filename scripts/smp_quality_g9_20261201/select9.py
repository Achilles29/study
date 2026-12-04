from core import *
from collections import Counter
import re
excluded={x['id']for x in json.loads((HERE/'REPLACEMENT-PLAN.json').read_text())};used=set(excluded);rows=list(csv.DictReader((ROOT/'docs/kurikulum/bank-soal-progres.csv').open(encoding='utf-8-sig')))
M={('matematika',1):('matematika',1,None),('matematika',6):('matematika',6,None),('matematika',7):('matematika',8,r'rerata|rata-rata|median|modus|data|jangkauan'),('matematika',8):('matematika',8,r'peluang|dadu|kartu|bola|ruang sampel'),('ipa',3):('sains-olimpiade-ipa',5,r'rangkaian|tegangan|arus|lampu|hambatan|muatan|elektron'),('ipa',4):('sains-olimpiade-ipa',5,r'magnet|lilitan|kompas'),('ipa',6):('sains-olimpiade-ipa',7,r'tanah|hujan|iklim|lereng|vegetasi|lahan|permukaan'),('ipa',8):('ipa',8,None),('bahasa-indonesia',2):('bahasa-indonesia',2,None),('bahasa-indonesia',4):('bahasa-indonesia',7,None),('bahasa-indonesia',5):('bahasa-indonesia',8,r'diskusi|pendapat|usul|argumen|sanggah|bukti'),('bahasa-indonesia',7):('bahasa-indonesia',3,None),('bahasa-indonesia',8):('bahasa-indonesia',8,None)}
out={s:{}for s in SUBJECTS}
for s in SUBJECTS:
 for n in range(1,9):
  selected=[];count=Counter();caps={'mudah':30,'sedang':10,'sulit':0}
  if s=='bahasa-indonesia'and n==2:caps={'mudah':0,'sedang':0,'sulit':20}
  if s=='bahasa-indonesia'and n==7:caps={'mudah':0,'sedang':10,'sulit':20}
  if(s,n)in M:
   ss,nn,pattern=M[s,n];r=next(r for r in rows if r['kelas']=='kelas-08-smp'and r['mapel']==ss and int(r['nomor_materi'])==nn);folder=ROOT/r['folder'];ids=json.loads((folder/'import-receipt.json').read_text())['question_ids']
   for no,i in enumerate(ids,1):
    if int(i)in used:continue
    q=LIVE[int(i)];d={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
    if count[d]>=caps[d]or(pattern and not re.search(pattern,q['prompt'],re.I)):continue
    item=retained(i,8,ss,folder,no);item['source'].update(target_subject=s,target_material=n,target_grade=9);selected.append(item);count[d]+=1;used.add(int(i))
  out[s][str(n)]=selected;print(s,n,'reused',len(selected),'new gaps',{d:v-count[d]for d,v in [('mudah',30),('sedang',30),('sulit',40)]if v>count[d]})
save(HERE/'G9-FOUNDATIONS.json',out)
