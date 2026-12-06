from pathlib import Path
import hashlib,json,itertools
S=Path(__file__).resolve().parent/'stage-85';f=S/'PLAN.json';p=json.loads(f.read_text());e={q['number']:q for q in p['entries']};checks={}
def ck(n,a,proof):
 q=e[n];assert q['new_options'][q['correct']]==a,(n,a,q['new_options'][q['correct']]);checks[str(n)]={'answer':a,'proof':proof}
def only(rows,test):
 v=[r[0]for r in rows if test(r[1:])];assert len(v)==1,v;return v[0]
ck(2,'Q','sponge')
ck(5,'P','wet inside')
ck(8,only([('P','RFF'),('Q','RFR')],lambda x:x[0]=='RFR'),'P round-flat-flat; Q round-flat-round')
ck(11,'R','whole star clear')
ck(14,'P','part of block above water line')
ck(17,'P dan S','ruler and box both plastic')
ck(20,'S','folded sheet')
ck(23,'Q','water enters and remains inside')
ck(26,'R','lentur = bendable')
ck(29,'P','cloth label material')
ck(31,only([('P',1,1),('Q',0,0),('R',1,0),('S',0,1)],lambda x:x==(1,0)),'bend yes; absorption not seen')
ck(34,'Q','entire BUKU legible')
ck(37,'R','drop below')
ck(40,only([('P',1,0),('Q',0,0),('R',1,0),('S',1,1)],lambda x:x==(1,1)),'changed and recovery')
ck(42,only([('P',1,1,0),('Q',1,1,1),('R',0,1,1),('S',1,1,None)],lambda x:x==(1,1,1)),'absorbs and both uses intact')
ck(45,'P dan Q','box and flat card same cardboard')
ck(48,only([('P','hard','bottom'),('Q','hard','float'),('R','soft','float'),('S','soft','bottom')],lambda x:x==('hard','float')),'hard and float')
ck(51,only([('P',1,None),('Q',1,0),('R',None,1),('S',1,1)],lambda x:x==(1,None)),'clear, flex unknown')
ck(54,min([('P',4),('Q',2),('R',3),('S',0)],key=lambda x:x[1])[0],'0 vs4,2,3')
ck(57,only([('P','hard',1),('Q','soft',0),('R','hard',0),('S','soft',1)],lambda x:x==('hard',0)),'hard opaque')
ck(61,only([('P',1,1,1),('Q',0,0,1),('R',1,0,None),('S',1,0,1)],lambda x:x==(1,0,1)),'three stated model checks')
ck(62,'Q menahan tiga balok pada catatan, tetapi tidak mempertahankan bentuk saat empat balok','exact hypothetical behavior not safety load')
rows=[('P',3,1,1),('Q',1,1,1),('R',3,3,1),('S',2,2,0)]
ck(63,only(rows,lambda x:x[0]==x[1]and x[0]>=2 and x[2]==1),'equal >=2 and intact')
rows=[('P','RFF'),('Q','RFR'),('R','RRR'),('S','RFS')]
ck(65,only(rows,lambda x:x[0]=='RFR'),'shape sequence')
ck(66,'P empat, Q dua',str((6-2,6-4)))
rows=[('P',4,2),('Q',2,2),('R',3,3),('S',4,4)]
v=[(a[0],b[0])for a,b in itertools.combinations(rows,2)if a[1]==b[1]and a[2]!=b[2]];assert v==[('P','S')]
ck(67,' dan '.join(v[0]),'same sample size, different retained')
ck(69,only([('P',1,0,1),('Q',1,0,0),('R',1,1,0),('S',0,0,0)],lambda x:x==(1,0,0)),'surface present, no below, inside unexamined')
rows=[('P','flex','opaque'),('Q','rigid','clear'),('R','rigid','opaque'),('S','flex','clear')]
ck(71,only(rows,lambda x:x==('rigid','opaque'))+' dan '+only(rows,lambda x:x==('rigid','clear')),'two different purposes')
rows=[('P','SFF'),('Q','SSS'),('R','SFS'),('S','SFO')]
stay=only(rows,lambda x:x[0][0]==x[0][1]==x[0][2]);recover=only(rows,lambda x:x[0][0]!=x[0][1]and x[0][0]==x[0][2])
ck(73,stay+' dan '+recover,'Q unchanged, R changes returns')
rows=[('P',3,2),('Q',4,1),('R',2,3),('S',1,4)];assert all(sum(x[1:])==5 for x in rows)
ck(75,only(rows,lambda x:x[0]>=3 and x[1]==2),'sum5, retained>=3 outside2')
rows=[('P','soft',0),('Q','soft',1),('R','hard',0),('S','soft',1)]
v=[x[0]for x in rows if x[1:]==('soft',1)];assert v==['Q','S']
ck(77,' dan '.join(v),'soft and recovery')
ck(79,only([('P','flex','clear',0),('Q','flex','opaque',1),('R','flex','opaque',0),('S','rigid','opaque',0)],lambda x:x==('flex','opaque',0)),'all three constraints')
ck(81,only([('P',1,1),('Q',0,0),('R',None,0),('S',1,0)],lambda x:x==(1,0)),'wet inside, no drop below')
ck(83,only([('P',0,3),('Q',1,3),('R',1,2),('S',None,3)],lambda x:x==(1,3)),'model shape and three uses')
ck(85,only([('P',1,1,1),('Q',1,0,0),('R',1,0,1),('S',0,0,1)],lambda x:x==(1,0,1)),'readable then hidden, same base')
rows=[('P','plastic','flex'),('Q','plastic','rigid'),('R','cloth','flex'),('S','wood','rigid'),('T','plastic','flex')]
v=[x[0]for x in rows if x[1:]==('plastic','flex')];assert v==['P','T'];ck(87,'dua','P and T')
ck(89,only([('P','block','absorb'),('Q','absorb','block'),('R','block','block'),('S','absorb','absorb')],lambda x:x==('block','absorb')),'correct layer roles')
ck(91,only([('P','rigid','opaque',4),('Q','rigid','opaque',3),('R','rigid','clear',3),('S','flex','opaque',2)],lambda x:x[:2]==('rigid','opaque')and x[2]<=3),'mass<=3 + required two properties')
ck(93,only([('P','box','card'),('Q','sheet','plastic'),('R','box','wood'),('S','box','plastic')],lambda x:x==('box','plastic')),'same box form to plastic')
ck(95,only([('P','flex',1,None),('Q','rigid',None,None),('R','flex',None,None),('S','flex',None,1)],lambda x:x==('flex',None,None)),'flex known, others unknown')
ck(96,'empat',str(2+1+1))
rows=[('P','RFR'),('Q','RRR'),('R','RFF'),('S','R?R')]
ck(97,only(rows,lambda x:x[0][0]==x[0][2]and x[0][1]=='?'),'same endpoints and middle unknown')
assert all(sum(x)==2 for x in [(1,1,0),(0,1,1),(1,0,1)])
ck(99,'tidak; masing-masing hanya memenuhi dua dari tiga syarat','three fail different constraints')
ck(100,only([('P','rigid','opaque','soft'),('Q','opaque','rigid','soft'),('R','clear','rigid','soft'),('S','opaque','rigid','hard')],lambda x:x==('opaque','rigid','soft')),'ordered purposes')
(S/'UJI-BAHAN.json').write_text(json.dumps({'status':'passed','count':len(checks),'plan_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'scope':'Selected visual material identity, physical property records, counts and multi-criterion comparisons; no real-world certification.','checks':checks},ensure_ascii=False,indent=2)+'\n')
print(len(checks),'reference checks')
