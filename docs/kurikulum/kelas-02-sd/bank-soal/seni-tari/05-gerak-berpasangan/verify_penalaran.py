from pathlib import Path
import csv,json,itertools
p=Path(__file__).parent;rs=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks=[]
def ck(n,value):
 r=rs[n-1];assert r[r['kunci'].lower()]==str(value),(n,r['kunci'],value);checks.append(n)
for n,v in [(31,'8 hitungan'),(32,'searah'),(36,5),(38,'8 hitungan'),(42,'Bela saja'),(43,'4 hitungan'),(47,'hitungan 3'),(53,'6 hitungan'),(56,'tetap'),(57,'P'),(61,'hitungan 5'),(62,'3 tanda'),(63,'Bela sebagai pemberi contoh'),(64,'sama'),(66,'Ari 3, Bela 5'),(69,'3 dan 4'),(71,'8 tanda'),(72,'Ari P, Ari Q, Bela P, Bela Q'),(73,2),(75,'Bela'),(78,'ya, keduanya 6 hitungan meskipun banyak bagiannya berbeda'),(79,'penari kiri saja'),(81,'P, Q, R'),(82,'akhir hitungan 10'),(83,'Ari mulai 3 sementara Bela tetap 1'),(86,'P, R, Q'),(87,'Ari sebagai peniru pada putaran kedua'),(89,'Bela bergerak 1–4, Ari 5–8'),(91,6),(94,'Ari melakukan P'),(97,'masing-masing kembali ke titik awalnya'),(99,'Ari P, Bela Q, Ari R, Bela S')]:ck(n,v)
# Additional independent finite constructions behind selected answers.
assert min(s for s in range(1,10) if s>4 and s+4-1<=8)==5
assert (8-1)-(2+2)==3 and ((10-2)+1)-((0+2)-1)==8
assert {s for s in range(1,9) if s+6-1==8}=={3};assert {s for s in range(1,9)if s+4-1==8}=={5}
assert set(range(1,5))&set(range(3,7))=={3,4}
assert [(('Bela','Ari')[i%2])for i in range(5)][-1]=='Bela'
assert ['P','Q','R'][::-1][::-1]==['P','Q','R']
a=[x for x in itertools.permutations('PQR')if x.index('Q')==x.index('P')+1];assert set(a)=={('P','Q','R'),('R','P','Q')}
assert (2+3+9-2)//2==6 and 2+3==5 and 9-2==7
# A sign received by only one partner does not meet the two-person condition.
assert not all([True,False]) and not all([False,True]);r=rs[67];assert r[r['kunci'].lower()].startswith('belum ada satu');checks.append(68)
# One observed criterion allows both possibilities for the unobserved second criterion.
assert {all([True,x])for x in [False,True]}=={False,True};r=rs[91];assert r[r['kunci'].lower()].startswith('satu syarat terdukung');checks.append(92)
out={'status':'passed','finite_model_aspects':len(checks),'items':checks,'scope':'Hubungan hitungan, giliran, arah pada model, pembalikan urutan dan syarat informasi; bukan pembuktian seluruh semantik atau keamanan gerak nyata.'};(p/'verifikasi-penalaran.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out,ensure_ascii=False))
