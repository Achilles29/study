from pathlib import Path
import json,hashlib
S=Path(__file__).resolve().parent/'stage-86';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
for n,a,proof in [
(2,'P','sun alone'),(5,'mencair','ice to liquid'),(8,'Q','only cloud'),(11,'R','ice cubes'),(14,'S','rain'),(17,'siang','30>27>24'),(20,'P','higher water line'),(23,'Q','right arrow'),(26,'R','liquid to invisible gas'),(29,'Selasa','single rain icon'),(31,'cerah, berawan, hujan','three pictograms'),(34,'empat derajat Celsius',str(28-24)),(37,'R','right left right'),(40,'Kamis','no rain and 29'),(43,'Q','separate processes solid to liquid and gas to liquid'),(46,'Q','2 rain, 2 clear'),(49,'S','clear then rain'),(52,'suhu sore tercatat lebih tinggi daripada pagi; angka siang belum diketahui','27>23, noon missing'),(55,'R','cloud sun cloud'),(58,'P','6→4, Q5→5'),(61,'Rabu','clear cloud rain'),(62,'air tercatat berkurang tiga pada P dan satu pada Q',str((8-5,8-7))),(63,'S','solid liquid gas'),(64,'angka suhu sore lebih tinggi dua derajat walau cuaca tercatat hujan',str(26-24)),(67,'R','rain right 26'),(69,'P','H N H'),(71,'Q','cloud 29 > cloud25'),(73,'R','ice4 liquid4 same model amount'),(75,'Sore','no rain permitted card available'),(77,'Q','right left up'),(78,'tiga hari dan empat catatan','1+2+1'),(81,'R','liquid gas liquid'),(83,'dua hari','2 known rain, 1 missing'),(84,'Senin, selisihnya empat derajat dibanding dua derajat pada Selasa',str((28-24,28-26))),(85,'Q','observation and possible rain'),(87,'S','possible rain / current assessed / permitted'),(89,'R','left then up so from right and below'),(91,'P dan S','08.00 and temperatures differ'),(93,'Q','24→28 no rain both known'),(95,'pagi dan sore di A berbeda; di B kedua catatan sama','A sun cloud; B rain rain'),(96,'dua hari jika hujan, satu hari jika tidak hujan','1+1 or 1+0'),(97,'P','surface water gas cloud droplets rain')]:ck(n,a,proof)
ck(65,only([('P',24,30,24),('Q',24,30,27),('R',27,26,28),('S',24,29,31)],lambda v:v[0]<v[2]<v[1]),'morning<evening<noon')
ck(79,only([('P',7,4,5),('Q',6,6,6),('R',6,7,4),('S',7,5,3)],lambda v:v[0]>=v[1]>=v[2]and v[0]>v[2]),'nonincreasing lower final')
rows=[('P',[1,0,1],[24,30,27]),('Q',[0,0,1],[24,28,30]),('R',[0,0,1],[24,30,27]),('S',[1,0,0],[24,30,27])]
ck(100,only(rows,lambda v:sum(v[0])==1 and v[0][0]==0 and v[1][1]>max(v[1][0],v[1][2])),'one rain no morning rain and noon highest')
(S/'UJI-CUACA.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected visual interpretation, data and reasoning; no actual forecasting or safety certification.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
