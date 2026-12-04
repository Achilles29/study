"""Check numerical equivalence, feasibility, explicit factual anchors, and authored cases."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,re,csv,hashlib,subprocess
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
BASE=ROOT/'docs/kurikulum/kelas-05-sd/bank-soal';checks=[]
materials={}
for file in BASE.glob('*/*/AUTHORING.json'):
 subject=file.parent.parent.name;n=int(file.parent.name[:2]);materials[subject,n]=json.loads(file.read_text())
assert len(materials)==24
def clean(s):return re.sub(r'\s+','',s).casefold()
def find(subject,n,needle):
 matches=[it for it in materials[subject,n]if clean(needle)in clean(it['prompt'].split('\n\n')[-1])]
 assert len(matches)==1,(subject,n,needle,len(matches))
 return matches[0]
def bind(subject,n,needle,prefix,calculation=None,source=None):
 it=find(subject,n,needle);assert clean(it['answer']).startswith(clean(prefix)),(needle,it['answer'],prefix)
 if calculation:
  expression,expected=calculation;assert eval(expression,{'__builtins__':{},'F':F,'min':min,'max':max,'next':next,'range':range})==expected,(needle,expression,expected)
 checks.append({'subject':subject,'material':n,'question_sha256':hashlib.sha256(it['prompt'].encode()).hexdigest(),'expected_answer':it['answer'],'calculation':calculation[0]if calculation else None,'factual_source':source,'result':'passed'})
def number(s):
 s=s.replace('.','').replace(',','.').strip()
 if re.fullmatch(r'\d+ \d+/\d+',s):
  a,b=s.split();return F(a)+F(b)
 return F(s)
integer_units={'kartu','lembar','bibit','buku','ubin','kelereng','bilangan','kendaraan','potongan','pasangan','pilihan','paket','bola','stiker','kancing','pensil','tiket','butir','persegi','persegi panjang','kubus','lapisan','keping','murid','anak','masukan','nomor','kali'}
for (subject,n),items in materials.items():
 assert len(items)==100 and Counter(q['difficulty']for q in items)=={'mudah':30,'sedang':30,'sulit':40}
 for it in items:
  s=it['source'];assert s['subject']==subject and s['material']==n and s['grade']=='sd_5'
  assert not re.match(r'^(Dengarkan:|Dini bercerita:)',it['prompt'])
  assert not re.search(r'\b(?:pilihan|ringkasan|judul|pengantar|jawaban|opsi) (?:pertama|kedua|ketiga|keempat)\b',it['explanation'],re.I),'Explanation must not depend on shuffled option position.'
  if subject=='matematika':
   proof=s['proof'];unit=proof['unit'];choices=[it['answer']]+it['wrong']
   vals=[number(x[:-len(unit)]if unit else x)for x in choices]
   assert len(set(vals))==4,(it['prompt'],choices)
   if unit.strip()in integer_units:assert vals[0].denominator==1 and vals[0]>=0,(it['prompt'],vals[0])
   if unit=='°':assert 0<vals[0]<180,(it['prompt'],vals[0])
   if s['skill']=='median dan rata-rata':
    low,high=map(int,re.findall(r'sama dengan (\d+)',it['prompt']));data=[low,low,int(vals[0]),high,high]
    assert data==sorted(data),(it['prompt'],data)
 for it in items:
  assert len({clean(it['answer']),*(clean(x)for x in it['wrong'])})==4 or(subject=='bahasa-indonesia'and n==8)

# Selected numerical/scientific interpretations checked separately from authored answers.
for n,needle,prefix,expr,expected in [
 (1,'Kecambah A dari 3 menjadi 8','A, karena bertambah 5','(8-3,9-5)',(5,4)),
 (1,'Kesimpulan mana sesuai data?','P menahan 18 g','(28-10,32-16)',(18,16)),
 (1,'wadah hitam awal 25','8°C','33-25',8),
 (1,'P awal 23°C','P naik 8°C','(31-23,32-26)',(8,6)),
 (2,'perubahan pada rangkaian P','turun 28','110-82',28),
 (3,'Perbandingan kepadatan terlihat','P 6 per m²','(12//2,24//6)',(6,4)),
 (4,'sudut datang terhadap normal','60°','90-30',60),
 (4,'sudut antara dua garis','120°','2*(90-30)',120),
 (4,'tinggi bayangan pada layar','12 cm','4*60//20',12),
 (4,'layar dipindah menjadi 80','16 cm','4*80//20',16),
 (4,'Perbandingan laju getaran','P 200 per detik','(400//2,450//3)',(200,150)),
 (4,'waktu rambat bunyi sampai pengamat','2 detik','680//340',2),
 (4,'pengamat berada 1.020','3 detik','1020//340',3),
 (4,'panjang lintasan bunyi pantul','68 m','2*34',68),
 (4,'Berapa waktu pulang-pergi','0,2 detik','F(68,340)',F(1,5)),
 (4,'bunyi pantul kembali dalam 0,3','51 m','340*F(3,10)/2',51),
 (4,'total daya empat lampu','20 W','4*5',20),
 (4,'energi pemakaian selama tiga','60 Wh','4*5*3',60),
 (4,'waktu dipersingkat menjadi dua','20 Wh','4*5*(3-2)',20),
 (5,'air pada akhir periode','90 satuan','100+30-20-15-5',90),
 (5,'hasil ukur akhir ternyata 85','ada selisih 5','90-85',5),
 (5,'tinggi hujan pada A','20 mm','200//100*10',20),
 (5,'tinggi hujan B dibanding A','sama, yaitu 20','100//50*10',20),
 (5,'hemat per satuan biaya','P 5 dan Q 8','(30//6,24//3)',(5,8)),
 (6,'lama perjalanan pertama','2 jam','11-1-8',2),
 (6,'tiba di Jayapura menurut','15.00 WIT','11+1+1+2',15),
 (6,'jarak A–B di lapangan','1,5 km','F(3*50000,100000)',F(3,2)),
 (6,'panjang rute A–B–C','3,5 km','F((3+4)*50000,100000)',F(7,2)),
 (6,'Perbandingan kepadatan rata-rata','P 50 orang','(100//2,150//5)',(50,30)),
 (8,'kue lengkap paling banyak','18','min(48//2,18,20)',18),
 (8,'hanya ditambah empat telur','20 kue','min(48//2,18+4,20)',20),
 (8,'Berapa penerimaan penjualan?','Rp100.000','20*5000',100000),
 (8,'Berapa seluruh biaya','Rp75.000','60000+20*500+5000',75000),
 (8,'keuntungan berdasarkan cakupan','Rp25.000','20*5000-60000-20*500-5000',25000),
 (8,'sisa layak jual menurut','10 barang','40+20-45-5',10),
 (8,'Setelah 30 penggunaan','160 satuan','100+30*2',160),
 (8,'Pada 30 penggunaan','guna ulang memakai 20','30*6-(100+30*2)',20),
 (8,'penggunaan bulat berapa','26 kali','100//(6-2)+1',26),
 (8,'stok akhir setelah enam','20 liter','50+6*10-6*15',20),
 (8,'hari penuh penggunaan 15','10 hari','50//(15-10)',10),
 (8,'Pilihan terbaik menurut tujuan','P–Q','8+10',18),
 (8,'Jika anggaran menjadi 9','Q–R','10+9',19),
 (8,'satu anggota baru bergabung','2 paket','(6+4+1)*2-20',2),
]:bind('ipas',n,needle,prefix,(expr,expected))

digest='https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works'
lungs='https://www.nhlbi.nih.gov/health/lungs/respiratory-system'
heart='https://www.nhlbi.nih.gov/health/heart/blood-flow'
kidney='https://www.niddk.nih.gov/health-information/kidney-disease/kidneys-how-they-work'
for needle,prefix,url in [
 ('sebagian besar zat gizi hasil pencernaan diserap','usus halus',digest),
 ('Saluran yang membawa makanan','kerongkongan',digest),
 ('Dua cabang utama trakea','bronkus',lungs),
 ('pertukaran oksigen dan karbon dioksida terutama','alveolus',lungs),
 ('Pembuluh yang membawa darah menjauhi','arteri',heart),
 ('Pembuluh yang membawa darah kembali','vena',heart),
 ('Saluran yang membawa urine','ureter',kidney),
 ('Fungsi kandung kemih','menyimpan urine',kidney),
]:bind('ipas',2,needle,prefix,source=url)
for needle,prefix,url in [
 ('Proklamasi Kemerdekaan Indonesia dibacakan pada tanggal','17 Agustus 1945','https://setneg.go.id/baca/index/membuka_catatan_sejarah_detik_detik_proklamasi_17_agustus_1945'),
 ('Sumpah Pemuda diikrarkan pada','28 Oktober 1928','https://muspada.kemenbud.go.id/sejarah-sumpah-pemuda/'),
 ('Sumpah Pemuda lahir dari','Kongres Pemuda II','https://muspada.kemenbud.go.id/sejarah-sumpah-pemuda/'),
 ('Museum Perumusan Naskah Proklamasi berkaitan','Laksamana Tadashi Maeda','https://iha.kemenbud.go.id/portfolio/museum-perumusan-naskah-proklamasi/'),
 ('Tanggal 10 November sebagai','Surabaya','https://anri.go.id/publikasi/berita/peringati-hari-pahlawan-pameran-binar-angkat-tema-peristiwa-pertempuran-10-november-1945'),
]:bind('ipas',7,needle,prefix,source=url)
report={'date':'2026-11-20','status':'passed','scope_bound_items':2400,'mathematics_numeric_equivalence_and_feasibility_items':800,'targeted_numeric_and_factual_checks':len(checks),'checks':checks,'limits':['Checks document bounded calculations, explicit factual anchors, and editorial curation; not an absolute guarantee or empirical difficulty calibration.']}
(HERE/'CONTENT-REVIEW.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in report.items()if k not in['checks','limits']},ensure_ascii=False))
