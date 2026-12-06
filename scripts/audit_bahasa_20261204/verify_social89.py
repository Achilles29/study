from pathlib import Path
import json,hashlib,itertools
S=Path(__file__).resolve().parent/'stage-89';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,d in [(4,'Paman','chart assigned books'),(10,'P','book shelf'),(16,'R','2+2'),(21,'Lia','Wednesday'),(31,'Ibu dan Kakak','retained chart Ibu bekal Kakak topi'),(35,'Q','books and reading glasses'),(39,'Senin tetap Rani; Selasa berganti dari Dito ke Nia','Monday same Tuesday changed'),(45,'sepupu','children of siblings'),(49,'R','ready and consent'),(55,'melipat kain kecil','unassigned'),(62,'empat untuk Nita dan dua untuk Bimo','4+2=6'),(64,'Raka menyusun dua kartu; Rina menyusun dua buku','4−2=2,6−4=2'),(67,'Raka, karena Dita terakhir memilih pada Selasa','last turn Dita'),(69,'Tio; Mira','same mother vs child of sibling of mother'),(70,'5 menit',str(20-10-5)),(72,'tiga buku',str(6-2-1)),(73,'R','Dita cards Raka books Nia cloth'),(75,'Dita dan Roni','cycle D R L repeats'),(77,'Q','choose read make store'),(78,'tersedia dua tempat, kebutuhan tiga, sehingga perlu kesepakatan ruang tambahan atau giliran','2<3'),(81,'belum, pendapat Lia mengenai permainan kartu dan balok belum tercatat','Lia missing'),(83,'satu lembar',str(2+3+1-5)),(85,'P','before6, all agreed, materials'),(87,'satu kursi',str(6-(6-1))),(89,'R','family + permission'),(91,'ya; satu ditambah dua sama dengan tiga buku','1+2=3'),(95,'Sore','available and quiet'),(97,'Nia','only new participant with no turn'),(99,'A','15<=20, all included, supplies already available'),(100,'Q','all three assigned, no Rina, agreed')]:ck(n,a,d)
v=[x for x in itertools.permutations(['Ayu','Bima','Citra'])if x[0]!='Ayu'and x[-1]=='Bima'];assert len(v)==1;ck(61,', '.join(v[0]),'Ayu not first Bima last')
ck(63,only([('P',3,1,1),('Q',4,1,1),('R',4,0,1),('S',4,1,0)],lambda x:x==(4,1,1)),'4 seats available third present')
ck(66,only([('P','RSBR'),('Q','RBBS'),('R','SRBR'),('S','RRBS')],lambda x:x[0][0]=='R'and x[0].count('B')==1 and x[0][1]!='S'),'3 criteria')
assert e[31]['keep_image']and e[31]['id']==16868
(S/'UJI-KELUARGA.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected diagrams, relationship, schedule and quantity checks; all fictional identities.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
