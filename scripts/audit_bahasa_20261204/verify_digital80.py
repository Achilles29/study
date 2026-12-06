from pathlib import Path
import hashlib,json
S=Path(__file__).resolve().parent/'stage-80'
f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0] for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(1,only([('P',1,0,1),('Q',1,1,1),('R',0,1,1),('S',1,1,0)],lambda x:x==(1,1,1)),'back, feet support, screen anterior')
ck(7,'R','table flat dry and centered')
ck(10,only([('P',1,1),('Q',0,1),('R',1,0),('S',0,1)],lambda x:x==(1,1)),'paper, no drink')
ck(19,only([('P',('L','L','L','L')),('Q',('L','J','L'))],lambda x:x[0]==('L','J','L')),'jeda di antara')
ck(31,only([('P',4,1,2),('Q',4,3,0)],lambda x:x==(4,3,0)),'example + cards only')
ck(36,'lima menit',str(3+2))
ck(37,only([('P','CDJ'),('Q','JCD'),('R','CJD'),('S','CCD')],lambda x:x[0]=='CJD'),'correct sequence')
ck(40,max([('P',2),('Q',5)],key=lambda x:x[1])[0],'5 vs 2 reports')
ck(43,only([('P',1,0),('Q',0,1),('R',1,0),('S',1,1)],lambda x:x==(1,1)),'screen front and paper close')
ck(46,'lima menit',str(sum([3,2])))
ck(50,only([('P',6,0),('Q',3,3)],lambda x:x[0]>0 and x[1]>0),'both example and discussion')
ck(53,only([('P',1,0),('Q',0,1),('R',1,1),('S',0,0)],lambda x:x==(1,1)),'readable and comfortable sound')
ck(55,'Q','footrest pictured')
ck(57,only([('P',0,1),('Q',1,1),('R',1,0),('S',0,0)],lambda x:x==(0,1)),'ready and without screen')
ck(60,'jeda tanpa layar','example checked, rest next')
ck(61,only([('P','CVG',3,2,3),('Q','JCG',2,3,3),('R','CJG',3,2,3),('S','CJGL',3,2,2)],lambda x:x==('CJG',3,2,3)),'example, break, picture; exact durations')
ck(62,'dua kartu',str((12-2*3-2)//2))
ck(64,only([('P',6,2,2),('Q',5,3,2),('R',5,5,0),('S',5,0,5)],lambda x:x[0]<=5 and min(x[1:])>0 and sum(x)==10),'screen at most 5; both other parts')
assert 2+3<=6<2+3+2
ck(65,'jeda, lalu kartu lingkaran','5 <= 6 < 7')
ck(66,'pada uji ini jumlah murid yang nyaman membaca bertambah satu',str(4-3))
ck(67,only([('P',1,1,1),('Q',1,0,0),('R',0,1,0),('S',1,1,0)],lambda x:x==(1,1,0)),'ready, paper, no path')
ck(68,'lima menit',str(10-2-3))
ck(69,only([('P',1,0),('Q',0,1),('R',1,1),('S',1,0)],lambda x:x==(1,1)),'clear screen and same print')
ck(71,only([('P',('L2','J1','L2','K2')),('Q',('L4','J1','K2')),('R',('L2','L2','K2','J1')),('S',('L2','J1','K4'))],lambda x:x[0]==('L2','J1','L2','K2')),'sequence and times')
ck(74,only([('P',1,0,1),('Q',1,1,1),('R',1,1,0),('S',0,1,1)],lambda x:x==(1,1,1)),'3 criteria')
ck(75,'sepuluh menit kegiatan, dua menit layar',str((2+3+2+3,2)))
ck(77,only([('P',5,2),('Q',4,1),('R',6,1),('S',4,2)],lambda x:x[0]<=4 and x[1]>=2),'screen <=4 and break >=2')
ck(79,'tidak; ketiga kartu menghabiskan sisa tiga menit',str(10-4-2-1-3))
rows=[('P',{1,2},{4},{2,3}),('Q',{1,2},{5},{3,4}),('R',{1,2},{3},{4,5}),('S',{1},{2},{3,4})]
ck(80,only(rows,lambda x:tuple(map(len,x))==(2,1,2) and max(x[0])<min(x[1])<min(x[2])),'disjoint and ordered')
assert 2+2==4
ck(81,'waktu layar sama, tetapi hanya P menempatkan jeda di tengah','2+2 vs 4; P break between')
ck(82,only([('P',0,1,1),('Q',1,1,1),('R',0,0,1),('S',0,1,0)],lambda x:x==(0,1,1)),'no screen, permission, image')
ck(83,'berkurang satu menit; total tujuh menit',str(((3+1)-3,3+2+1+1)))
ck(85,only([('P',5,3),('Q',3,5),('R',4,5),('S',3,3)],lambda x:min(x)>=4),'each group >=4')
ck(86,'enam menit seluruhnya; empat menit layar',str((3+2+1,3+1)))
ck(87,'empat menit layar dan enam menit tanpa layar',str((6-2,4+2)))
ck(88,only([('P','CJK',(5,1,2)),('Q','CDJK',(3,2,1,2)),('R','CDKJ',(3,2,2,1)),('S','CJK',(3,1,4))],lambda x:x==('CDJK',(3,2,1,2))),'exact sequence/time')
ck(90,only([('P',4,4,2),('Q',4,2,2),('R',6,2,2),('S',4,2,4)],lambda x:x==(6-2,2,2+2)),'transfer 2 to paper')
ck(93,'Q saja','P break after; Q break during')
ck(95,only([('P','CK',(4,6)),('Q','JCK',(2,4,4)),('R','CJK',(4,2,4)),('S','CJK',(4,2,5))],lambda x:x[0]=='CJK' and sum(x[1])==10),'sequence and total')
ck(97,'tebak warna saja',str(10-(3+2+2+2)))
ck(99,'3 menit layar, 2 menit jeda, 5 menit kartu',str((3,2,10-3-2)))
(S/'UJI-JEDA.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected fictional schedule arithmetic and layout constraints; not medical guidance.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'checks')
