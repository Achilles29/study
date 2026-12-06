from pathlib import Path
import json,hashlib,itertools
S=Path(__file__).resolve().parent/'stage-90';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,d in [(4,'Q','library sign'),(8,'R','slow walk sign'),(13,'Bimo','Ayu Bimo Citra order'),(17,'Kertas bersih','local label'),(21,'Kelas 1B','1B after1A'),(31,'S','quiet reading discussion'),(33,'satu murid',str(3-2)),(36,'bernyanyi','class→hall'),(40,'R','A B C once'),(44,'pinjam buku bertanda boleh pulang setelah dicatat; baca buku lain di tempat','A home after record B in room'),(48,'Dina','picture sheet assignment'),(52,'ya, empat tepat cukup','2+1+1=4'),(55,'pagi','morning open'),(64,'masih kurang satu kartu untuk memenuhi semua kebutuhan',str(3+2+3-7)),(65,'Guru, lalu petugas perpustakaan','retained clear roles'),(68,'tiga giliran',str(6-2-1)),(71,'5 menit',str(15-5-5)),(73,'P dan S','agreed reader and card arranger'),(75,'Beni','swap'),(76,'tiga dan tiga','8−2=6, each>=3'),(77,'S','reading, available, accessible'),(81,'R','returned not reserved'),(82,'ya, dengan giliran 10 dan 5 menit','10+5=15'),(85,'P','available approved announced'),(86,'tempat duduk kurang satu jika semua duduk bersamaan',str(4+3-6)),(87,'pasang dua karya dengan kesepakatan dan atur giliran karya ketiga tanpa menutup jadwal','2 slots three works'),(89,'Q','class allowed available'),(91,'tidak; tersisa empat, kurang satu',str((9-3-2,5-(9-3-2)))),(93,'S','time place no private contact'),(95,'R','3 distinct people approved'),(96,'A, lalu C','B exception then original order'),(98,'5 menit',str(5+5+10-15)),(100,'Q','<=15, access and permission')]:ck(n,a,d)
perm=[x for x in itertools.permutations('ABC')if x[0]=='A'and x[2]!='B'];assert len(perm)==1;ck(61,', '.join(perm[0]),'A morning B not late')
ck(63,only([('P',1,0,1),('Q',1,1,1),('R',0,1,1),('S',1,1,0)],lambda x:all(x)),'all three yes')
ck(66,only([('P','DCAB'),('Q','ACDB'),('R','ADCB'),('S','ADBC')],lambda v:v[0][0]=='A'and v[0][-1]=='B'and'DC'in v[0]),'A first B last DC adjacent')
ck(69,only([('P','ACB'),('Q','ABC'),('R','BAC'),('S','ACA')],lambda v:v[0][0]=='A'and v[0][-1]!='B'and set(v[0])==set('ABC')),'all classes A first B not last')
assert e[65]['keep_image']and e[65]['id']==17136
(S/'UJI-SEKOLAH.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected signage, roles, schedule, quantity and rule constraints.' ,'checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
