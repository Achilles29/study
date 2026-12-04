from core import *
from collections import Counter
import re
LIVE={int(q['id']):q for q in json.loads(Path('/root/backups/smp8-batch1-20261130/before.json').read_text())['questions']}
USED={i for i,q in LIVE.items()if any(x['grade']=='smp_8'for x in q['scopes'])};OUT={}
def src(s,n,g=7):return(g,s,n)
M={
'matematika':{7:[src('matematika',6,6)],8:[src('matematika',7),src('matematika',8)]},
'bahasa-indonesia':{1:[src('bahasa-indonesia',1)],3:[src('bahasa-indonesia',4)],7:[src('bahasa-indonesia',7)],8:[src('bahasa-indonesia',8)]},
'bahasa-inggris':{2:[src('bahasa-inggris',3)],3:[src('bahasa-inggris',6)],4:[src('bahasa-inggris',4)],5:[src('bahasa-inggris',5)],6:[src('bahasa-inggris',7)],8:[src('bahasa-inggris',8)]},
'ipa':{2:[src('pengayaan-sains-olimpiade-ipa',2,6)],3:[src('ipas',2,6)],4:[src('pengayaan-sains-olimpiade-ipa',7,6)],6:[src('pengayaan-sains-olimpiade-ipa',6,5)],7:[src('ipa',5)],8:[src('sains-olimpiade-ipa',8)]},
'ips':{1:[src('ips',2)],2:[src('sosial-olimpiade-ips',4)],3:[src('sosial-olimpiade-ips',2)],4:[src('ips',4)],7:[src('ips',5)],8:[src('sosial-olimpiade-ips',8)]},
'pendidikan-pancasila':{1:[src('pendidikan-pancasila',1)],2:[src('pendidikan-pancasila',2)],3:[src('pendidikan-pancasila',5)],4:[src('pendidikan-pancasila',3)],5:[src('pendidikan-pancasila',4)],6:[src('pendidikan-pancasila',7)],7:[src('pendidikan-pancasila',8)],8:[src('pendidikan-pancasila',8,6)]},
'pjok':{1:[src('pjok',2)],2:[src('pjok',3)],3:[src('pjok',4)],5:[src('pjok',5)],6:[src('pjok',6)],7:[src('pjok',7)],8:[src('pjok',8)]},
'informatika':{1:[src('informatika',4)],2:[src('informatika-kompetitif',6)],3:[src('informatika',3)],4:[src('informatika-kompetitif',4)],5:[src('informatika',5)],6:[src('informatika',6)],7:[src('informatika',7)],8:[src('informatika',8)]},
'koding-dan-kecerdasan-artifisial':{1:[src('koding-dan-kecerdasan-artifisial',1)],2:[src('koding-dan-kecerdasan-artifisial',2)],3:[src('koding-dan-kecerdasan-artifisial',3)],4:[src('koding-dan-kecerdasan-artifisial',4)],5:[src('koding-dan-kecerdasan-artifisial',5)],6:[src('koding-dan-kecerdasan-artifisial-pradasar',6,6)],7:[src('koding-dan-kecerdasan-artifisial',6)],8:[src('koding-dan-kecerdasan-artifisial',8)]},
'seni-musik':{1:[src('seni-musik',1)],2:[src('seni-musik',3)],3:[src('seni-musik',5)],4:[src('seni-musik',6)],5:[src('seni-musik',5,6)],6:[src('seni-musik',7)],7:[src('seni-musik',8)],8:[src('seni-musik',8,6)]},
'seni-rupa':{1:[src('seni-rupa',1),src('seni-rupa',2)],2:[src('seni-rupa',3)],3:[src('seni-rupa',4)],5:[src('seni-rupa',5)],6:[src('seni-rupa',8)],7:[src('seni-rupa',7)],8:[src('seni-rupa',8,6)]},
'seni-tari':{1:[src('seni-tari',2)],2:[src('seni-tari',3)],3:[src('seni-tari',1),src('seni-tari',4)],4:[src('seni-tari',6)],5:[src('seni-tari',5)],6:[src('seni-tari',7)],7:[src('seni-tari',8)],8:[src('seni-tari',8,6)]},
'matematika-olimpiade':{1:[src('matematika',3)],2:[src('matematika-olimpiade',2)],3:[src('matematika-olimpiade',3)],4:[src('matematika-olimpiade',4)],5:[src('matematika-olimpiade',5)],6:[src('matematika-olimpiade',6)],8:[src('matematika-olimpiade',8)]},
'informatika-kompetitif':{1:[src('informatika-kompetitif',6)],2:[src('informatika-kompetitif',1)],4:[src('informatika',2)],5:[src('informatika-kompetitif',8)],6:[src('informatika-kompetitif',5)],7:[src('informatika-kompetitif',7)],8:[src('informatika-kompetitif',2)]},
'sains-olimpiade-ipa':{2:[src('pengayaan-sains-olimpiade-ipa',2,6)],4:[src('pengayaan-sains-olimpiade-ipa',6,5)],5:[src('pengayaan-sains-olimpiade-ipa',4,6)],6:[src('sains-olimpiade-ipa',4)],7:[src('sains-olimpiade-ipa',7)],8:[src('sains-olimpiade-ipa',1)]},
'sosial-olimpiade-ips':{1:[src('pengayaan-sosial-olimpiade-ips',6,6)],2:[src('sosial-olimpiade-ips',3)],4:[src('ips',5)],5:[src('sosial-olimpiade-ips',5)],6:[src('sosial-olimpiade-ips',1)],7:[src('informatika',3)],8:[src('pengayaan-sosial-olimpiade-ips',8,6)]},
'logika-dan-riset':{1:[src('logika-dan-riset',3)],2:[src('logika-dan-riset',5)],3:[src('logika-dan-riset',1)],4:[src('informatika-dan-literasi-digital',6,6)],5:[src('logika-dan-riset',4)],6:[src('logika-dan-riset',6)],7:[src('sosial-olimpiade-ips',8)],8:[src('logika-dan-riset',8)]}
}
for s in SUBJECTS:
 if s.startswith('prakarya-'):M[s]={n:[src(s,n)]for n in range(1,9)}
# Strict filters where a source unit has broader coverage than the assigned topic.
FILTER={('ipa',2):r'cerna|nutrisi|gizi|makanan|usus|lambung|enzim',('ipa',3):r'napas|jantung|darah|ginjal|ekskresi|paru|oksigen',('ipa',4):r'energi|kerja|usaha|gerak|pesawat|tuas|katrol',('sains-olimpiade-ipa',4):r'bunyi|cahaya|getar|gelombang|pantul',('informatika-kompetitif',5):r'jaringan|simpul|jalur|sisi|graf|rute|lintas|terhubung',('pendidikan-pancasila',6):r'pendapat|diskusi|ekspresi|menyanggah|kritik|tanggapan|musyawarah|suara'}
for s in SUBJECTS:
 for n in range(1,9):
  items=[];counts=Counter()
  for g,subject,mat in M.get(s,{}).get(n,[]):
   row=next(r for r in ROWS if r['kelas']==f'kelas-0{g}-'+('smp'if g==7 else'sd')and r['mapel']==subject and int(r['nomor_materi'])==mat);p=ROOT/row['folder'];receipt=p/'import-receipt.json'
   if not receipt.exists():continue
   for number,ident in enumerate(json.loads(receipt.read_text())['question_ids'],1):
    q=LIVE[int(ident)];d={'easy':'mudah','medium':'sedang','hard':'sulit'}[q['question_difficulty']]
    if int(ident)in USED or counts[d]>={'mudah':30,'sedang':30,'sulit':20}[d]or q['status']!='published':continue
    if(s,n)in FILTER and not re.search(FILTER[s,n],q['prompt'],re.I):continue
    if s=='ipa'and n==2 and re.search(r'urine|ginjal|paru|jantung|neraca air',q['prompt'],re.I):continue
    scope=next(x for x in q['scopes']if x['grade']==('smp_7'if g==7 else f'sd_{g}')and x['subject']==CODES.get(subject,subject))
    items.append({'difficulty':d,'existing':{**q,'scope_difficulty':scope['difficulty']},'source':{'kind':'shared_reviewed_foundation','question_id':int(ident),'content_version':int(q['content_version']),'fingerprint':q['fingerprint'],'folder':row['folder'],'number':number,'source_subject':subject,'target_subject':s,'target_material':n,'alignment':'Prasyarat terkurasi yang relevan untuk pendalaman topik kelas8; isi dan versi sumber tetap. Pemetaan dan batas cakupan ditinjau sebelum impor.'}});USED.add(int(ident));counts[d]+=1
  OUT.setdefault(s,{})[str(n)]=items
  print(s,n,len(items),dict(counts))
save(HERE/'FOUNDATIONS-DRAFT.json',OUT)
