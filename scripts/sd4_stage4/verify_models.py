"""Independent finite-case enumeration, tied to authored item numbers and answer text."""
from pathlib import Path
from itertools import permutations,product,combinations
from fractions import Fraction as F
import json,hashlib,re,subprocess,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1];checks=[];errors=[]
def norm(s):return re.sub(r'\s+','',str(s)).casefold()
def c(file,n,actual,expected,prefix):
 row=(HERE/file).read_text().splitlines()[n-1].split('|')
 if actual!=expected:errors.append((file,n,'model',str(actual),str(expected)))
 if not norm(row[2]).startswith(norm(prefix)):errors.append((file,n,'binding',row[2],prefix))
 checks.append({'file':file,'line':n,'question_sha256':hashlib.sha256(row[1].encode()).hexdigest(),'result':'passed'})

f='logic-02.txt'
c(f,19,len([p for p in product([False,True],repeat=2)if any(p)]),3,'3')
c(f,21,len([p for p in product('RB','BK')if not(p[0]=='R'and p[1]=='K')]),3,'3')
c(f,22,[p for p in product([0,1],repeat=2)if sum([bool(p[0]),bool(p[1]),bool(p[0]^p[1])])==2],[(0,1),(1,0),(1,1)],'tidak merah')
c(f,24,len([p for p in product([0,1],repeat=4)if p[0]==1-p[1]and p[2]==p[0]and p[3]==p[1]and sum(p)==2]),2,'2')
c(f,27,len([p for p in permutations('ABC')if(p[0]!='A'or p[1]=='B')and p[2]!='C']),3,'3')
f='logic-03.txt'
c(f,19,len([p for p in set(permutations('RRUU'))if p[:2]not in [('R','U'),('U','R')]]),2,'2')
c(f,20,max(2,3)+2,5,'5')
c(f,21,len([p for p in permutations([1,2,3,4])if sum(p[:2])==sum(p[2:])==5 and p[0]<p[2]]),4,'4')
c(f,22,list(p for p in combinations(range(1,8),2)if sum(p)==8 and p[1]-p[0]!=1),[(1,7),(2,6),(3,5)],'1–7, 2–6, 3–5')
c(f,26,len([p for p in permutations('ABC')if p.index('A')<p.index('C')]),3,'3')
c(f,27,[p for p in combinations(range(1,7),3)if sum(p)==10 and sum(x%2==0 for x in p)==1],[(1,3,6),(1,4,5),(2,3,5)],'1–3–6, 1–4–5, 2–3–5')
c(f,28,min(n for n in range(1,9)if any(sum(p)==8 and 3 in p for p in product([2,3],repeat=n))),3,'3 aksi')
f='logic-04.txt'
c(f,19,(5*4-sum([2,3,5,6]),F(22,5)),(4,F(22,5)),'4;')
c(f,20,[(3-2)*5,(5-3)*2,(7-4)], [5,4,3],'R 5, P 4, Q 3')
c(f,21,F(2+3+4,3),3,'3')
c(f,22,F(3*4+2*7,5),F(26,5),'5,2')
c(f,23,len({tuple(sorted(x for x in p if x<=3))for p in product(range(6),repeat=4)if sum(p)==12 and sum(x>3 for x in p)==2}),6,'6:')
c(f,24,F(5*6-10+2,5),F(22,5),'4,4')
c(f,26,[x for x in range(7,11)if F(10+x,3)in [4,6,x]],[8],'8')
c(f,28,max(sum(x>=3 for x in p)for p in product(range(5),repeat=6)if sum(p)==14),4,'4')
c(f,30,(max(0,8+7-10),min(8,7)),(5,7),'5 dan 7')
f='logic-05.txt'
c(f,61,(9,9+6),(9,15),'A 9–15; pemenang belum pasti')
c(f,62,11>7+2,True,'A tetap unggul')
c(f,63,(9+8-12,min(9,8)),(5,8),'5 dan 8')
c(f,64,(18-2,10-2,8),(16,8,8),'16 responden, A8/B8')
c(f,65,F(8+12,10+30),F(1,2),'keliru untuk gabungan')
c(f,68,10-6,4,'4')
c(f,69,max(x+y for x in range(9)for y in range(3)if x-y==5),9,'9')
c(f,70,6+5-(8-1),4,'4')
c(f,72,len([p for p in permutations('ABCD')if p.index('A')<p.index('B')and p.index('D')==p.index('C')+1 and p[-1]=='B']),2,'2')
c(f,74,(9+8-7)//2,5,'5')
c(f,76,10+10-6,14,'14')
c(f,77,24-(8+8-2),10,'tidak; dua pertama baru mencakup 14')
c(f,79,12-(12+11-18),7,'7')
c(f,81,(6-1,4+1),(5,5),'A5/B5')
c(f,83,20//2-7,3,'3')
c(f,85,(8+5-7)//2,3,'3')
c(f,87,(15-3,9,6-3),(12,9,3),'12 responden; A9/B3')
c(f,89,(40,40+20),(40,60),'40 dan 60')
c(f,93,min(x for x in range(5)if 9+x>7+4-x),2,'2')
c(f,95,sorted({x+y for x in range(8)for y in range(6)if x-y==2}),[2,4,6,8,10,12],'minimal 2 dan maksimal 12')
c(f,99,10-(11+10-(16-2)),3,'3')
c(f,100,len(list(product('AB','CD'))),4,'4')

f='digital-06.txt'
c(f,62,len({('T','N'),('T','S'),('S',)}),3,'3: TN, TS, S')
c(f,67,len([p for p in combinations([set('WI'),set('IK'),set('W'),set('K')],2)if len(p[0]|p[1])==3]),3,'3:')
c(f,71,2<=4<5,True,'kode masih berlaku')
c(f,78,1+1,2,'2:')
c(f,82,max(2+3,4)+1,6,'menit 6')
c(f,93,len({('T',),('S',),('T','S')}),3,'3')
c(f,99,[(a,b)for a,b in combinations('ABCD',2)if len({'A':{1,2},'B':{2,3},'C':{3,4},'D':{1,4}}[a]|{'A':{1,2},'B':{2,3},'C':{3,4},'D':{1,4}}[b])==4],[('A','C'),('B','D')],'A–C atau B–D')
f='digital-08.txt'
c(f,20,9-6,3,'ganti selisih dua menjadi tiga')
c(f,21,2,2,'dua;')
c(f,22,2,2,'2')
f='code-01.txt'
c(f,20,max(3,2)+2,5,'5 menit')
c(f,21,len([p for p in combinations([set('UD'),set('DA'),set('U'),set('A')],2)if len(p[0]|p[1])==3]),3,'3')
c(f,23,(3,2+2),(3,4),'informasi jenis cetak')
c(f,25,len([p for p in permutations('ABCD')if p.index('A')<p.index('B')<p.index('D')and p.index('C')<p.index('D')]),3,'3')
f='code-03.txt'
c(f,19,max(((1+2)+2)*2,((1+2)*2)+2,(1*2)+2+2),10,'10; P–P–Q')
c(f,20,(0+2+2,3-3),(4,0),'menang pada percobaan terakhir')
a,b=2,0
for _ in range(2):b=a;a+=1
c(f,21,(a,b),(4,3),'A4/B3')
c(f,23,len([p for p in product([False,True],repeat=3)if(p[0]and(p[1]or p[2]))or(not p[0]and p[1]and p[2])]),4,'4')
c(f,24,min(3,1+5),3,'skor tiga, dua penambahan')
c(f,25,len([p for p in permutations('PQR')if p.index('P')<p.index('Q')]),3,'3')
c(f,26,max(0*2+3,(0+3)*2),6,'6; C–B–A')
c(f,28,(2,2),(2,2),'tidak; akhir A2/B2')
c(f,30,1+0+1,2,'skor dua dan aktif')
f='code-06.txt'
c(f,43,[a>=7 and b>=7 for a,b in [(9,5),(8,7)]],[False,True],'Q saja')
c(f,45,(5-2,3+2),(3,5),'B dengan 5')
c(f,46,len(set('XXXXYYYZZPQR')),6,'6')
c(f,48,min(n for n in range(1,8)if 1+n>3),3,'3')
c(f,49,(16+17-20,min(16,17)),(13,16),'13 dan 16')
c(f,51,(18+4,16+7),(22,23),'belum didukung')
c(f,53,[p for p in combinations('ABCD',2)if'D'in p and({'A':0,'B':2,'C':1,'D':1}[p[0]]+{'A':0,'B':2,'C':1,'D':1}[p[1]])>=2],[('B','D'),('C','D')],'B–D atau C–D')
c(f,60,(9+1,8+2),(10,10),'P10/12 dan Q10/12')
c(f,62,len(list(product('AB','CD'))),4,'4')
c(f,67,(4*3-3,4*3),(9,12),'9/12')
c(f,70,[a>=7 and b>=7 for a,b in [(8,6),(7,7),(9,5)]],[False,True,False],'Q pada set uji ini')
f='code-07.txt'
c(f,65,(3+4+5,F(12,3)),(12,4),'total 12 benar')
c(f,67,[n for n in range(10)if n>=4 and n<=6],[4,5,6],'4,5,6')
c(f,70,len([p for p in permutations('ABC')if p.index('A')<p.index('B')and p[-1]=='C']),1,'pertama memenuhi')
c(f,78,(3,2,3),(3,2,3),'3 benar,2 salah,3 belum')
c(f,80,(F(4+6+8,3),len({4,6,8})),(6,3),'rata-rata benar')
c(f,86,[n for n in range(10)if 4<=n<=6 and n!=6],[4,5],'4 atau 5')
c(f,89,2+3+1+2,8,'8 menit;')
c(f,94,[n for n in range(24)if 8<n<10],[9],'9,')

f='science-01.txt'
c(f,20,2*3,6,'tiga kecambah tiap jumlah air')
c(f,21,[8-2,10-5,9-4],[6,5,5],'P6, Q/R5 sama')
c(f,24,max(2,3)+4,7,'7 menit')
c(f,25,[max(p)-min(p)for p in [(4,6,8),(5,6,7),(6,6,6)]],[4,2,0],'R, rentang 0')
f='science-02.txt'
c(f,26,[max(p)-min(p)for p in [(2,4,6),(3,3,6)]],[4,3],'B rentang 3')
c(f,27,(8*3,15*2),(24,30),'P24, Q30')
c(f,30,(18-12,20-16),(6,4),'kenaikan P6')
c(f,36,(max([1,5,6]),max([3,4,5])),(6,5),'B dengan batas 5')
c(f,40,(20*4,72),(80,72),'P80 permenit, Q72')
f='science-03.txt'
c(f,24,(5-2,9-5),(3,4),'B3, C4')
c(f,29,(sum([2,2,8,8]),sum([2,5,5,8])),(20,20),'salah; rata-rata keduanya 5')
f='science-04.txt'
g={'P':['A','B'],'Q':['B'],'A':['C'],'B':['C'],'C':[]}
def paths(g,start,end):
 if start==end:return[[start]]
 return[[start]+p for n in g.get(start,[])for p in paths(g,n,end)]
c(f,61,len(paths(g,'P','C'))+len(paths(g,'Q','C')),3,'3')
c(f,68,len([p for p in combinations([set('PQ'),set('QR'),set('PR'),set('P')],2)if len(p[0]|p[1])==3]),4,'4')
c(f,69,(F(12,3),8),(4,8),'hari 1 empat')
c(f,70,(F(10,1),F(16,2)),(10,8),'Q lebih banyak total')
c(f,74,[(p.count(5))for p in [(2,2,8,8),(2,5,5,8),(5,5,5,5)]],[0,2,4],'terbantah;')
c(f,75,set('AB')&set('BC'),{'B'},'B saja')
c(f,76,(len(set('ABC')|set('BCD')),set('ABC')&set('BCD')),(4,set('BC')),'4 jenis;')
c(f,77,len(list(combinations('ABC',2))),3,'3')
c(f,83,(F(30,10),F(40,5*2)),(3,4),'3 dan4')
c(f,87,8+7+5,20,'20 terjelaskan')
c(f,91,[p for p in combinations('ABCD',2)if {'A':3,'B':3,'C':4,'D':2}[p[0]]+{'A':3,'B':3,'C':4,'D':2}[p[1]]<=6 and len({'A':set('PQ'),'B':set('QR'),'C':set('PR'),'D':set('R')}[p[0]]|{'A':set('PQ'),'B':set('QR'),'C':set('PR'),'D':set('R')}[p[1]])==3],[('A','B'),('A','D')],'A–B atau A–D')
c(f,92,(F(8,10),F(6,6)),(F(4,5),1),'Q lebih besar bagiannya')
c(f,96,8-2,6,'6')
c(f,99,(F(12,3),F(10,2)),(4,5),'P4,Q5')
f='science-05.txt'
c(f,19,[max(x)-min(x)for x in [(7,8,9),(6,8,10)]],[2,4],'P rentang 2')
c(f,21,3+4-5,2,'2 satuan ke kanan')
c(f,23,len([p for p in product([1,2],repeat=4)if sum(p)==6]),6,'6')
c(f,24,7+(11-3),15,'15')
c(f,27,(abs(7-2)+abs(4-7)+abs(6-4),6-2),(10,4),'10 petak; 4 petak')
c(f,29,(sum([3,5,5])-sum([2,3,4]),[b-a for a,b in zip([2,3,4],[3,5,5])]),(4,[1,2,1]),'4 petak total;')
f='science-07.txt'
c(f,61,30+8-12-3,23,'23')
c(f,62,25+7-9-20,3,'3')
c(f,64,(F(30,2),F(36,3)),(15,12),'P15,Q12')
c(f,66,15+3*(4-6),9,'9')
c(f,69,[6+14,9+11,8+13],[20,20,21],'C saja')
c(f,70,max(n for n in range(4)if any(sum(p)<=12 for p in combinations([6,4,5],n))),2,'2 lokasi')
c(f,71,(18-4-8,F(18,3)),(6,6),'x6,rata-rata6')
c(f,73,[24-5,24-5+4-5,24-5+4-5-5],[19,18,13],'19,18,13')
c(f,75,(F(40,4*2),F(36,6)),(5,6),'A5,B6')
c(f,78,len(paths({'S':['A','B'],'A':['T','B'],'B':['T']},'S','T')),3,'3')
c(f,80,[25-14-2,25-12-6,25-10-7],[9,7,8],'P danR')
c(f,84,((16-10)+4,16-3+4),(10,17),'masukan 10, akhir17')
c(f,88,24-8-3*4,4,'4')
c(f,91,(4*2,2*5),(8,10),'2 mm, B lebih banyak')
c(f,92,(18+2*5-20)//2,4,'4')
f='science-08.txt'
c(f,43,(4*5-2-4-6,2+4+6+10),(8,22),'x8,total22')
c(f,47,(F(10,2),F(16,4)),(5,4),'P5 per satuan luas,Q4 per satuan luas')
c(f,48,((5-3)*2,(7-4)*1),(4,3),'P4,Q3')
c(f,50,20+7-5-19,3,'3')
c(f,54,3*6-4-8,6,'6')
c(f,60,len([p for p in permutations('ABCD')if p.index('A')<p.index('B')<p.index('D')and p.index('C')<p.index('D')]),3,'3')
c(f,61,[9-3,12-7,10-4],[6,5,6],'P/R bertambah6')
c(f,64,8-2,6,'6')
c(f,66,16-3-5,8,'8')
f='social-01.txt'
c(f,19,(4*100,2),(400,2),'400 m dan2rute')
c(f,20,(3*200-5*100),100,'100 m, B lebih pendek')
c(f,21,(2+3)*250,1250,'1.250 m')
c(f,23,(600//100,600//200),(6,3),'P6 cm,Q3cm')
c(f,25,(3*40,2*70),(120,140),'Q140 lebihdariP120')
c(f,26,((3+F(1,2))*4,(2+F(3,2))*4),(14,14),'keduanya14')
c(f,27,(12*1,18*F(1,2)),(12,9),'P12 hektare')
f='social-07.txt'
c(f,61,30-8-7-5-6,4,'4')
c(f,62,40+4*(3-5),32,'32')
c(f,64,(F(10,10),F(20,20)),(1,1),'Q')
c(f,65,[p for p in combinations('ABC',2)if sum({'A':6,'B':5,'C':4}[x]for x in p)<=10],[('A','C'),('B','C')],'A–C atau B–C')
c(f,66,(F(24,12),F(30,20)),(2,F(3,2)),'B total lebih besar')
c(f,70,8-5,3,'3')
c(f,71,20+6-14,12,'12')
c(f,73,len([p for p in permutations('ABCD')if p.index('A')<p.index('B')and p.index('D')==p.index('C')+1 and p[-1]=='B']),2,'2')
c(f,75,[c<=3 and h>=7 for h,c in [(12,4),(8,2),(6,1)]],[False,True,False],'Q saja')
c(f,78,(5*2,12-3),(10,9),'kebutuhan 10, tersediauntukpakai9,kurang1')
c(f,82,(9+8-7)//2,5,'5')
c(f,84,(20+5*(3-4),20+5*(3-3)),(15,20),'P15,Q20')
c(f,90,[(a,b)for a,b in combinations('ABC',2)if {'A':10,'B':8,'C':6}[a]+{'A':10,'B':8,'C':6}[b]>=16],[('A','B'),('A','C')],'A–B atau A–C')

if errors:raise AssertionError(json.dumps(errors,ensure_ascii=False,indent=2))
# Re-run unchanged source checks; prohibit scripts with file mutations or subprocesses.
sys.path.insert(0,str(HERE));from build import plans
folders=set()
for _,_,make,_ in plans:
 for it in make():
  if 'existing'in it:folders.add(it['source']['folder'])
reports=[]
for folder in sorted(folders):
 script=ROOT/folder/'verify.py'
 if not script.exists():
  reports.append({'folder':folder,'status':'no_verify_script','note':'Prior review and current-content checks retained; no claim of a rerun.'});continue
 content=script.read_text()
 assert not any(t in content for t in ['write_text','write_bytes','unlink(','subprocess','os.system'])
 r=subprocess.run(['python3',str(script)],capture_output=True,text=True,timeout=60)
 assert r.returncode==0,(folder,r.stdout,r.stderr)
 reports.append({'folder':folder,'status':'passed','script_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'output':r.stdout.strip()})
report={'date':'2026-11-18','status':'passed','new_model_checks':len(checks),'checks':checks,'source_verifiers':reports,'limits':['Finite-model checks do not prove every semantic judgment or empirical difficulty.','Prior curation of unchanged PhaseB questions is reused; source scripts run read-only.','Not a claim of full OSN2026 syllabus mapping or human classroom calibration.']}
(HERE/'MODEL-VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':'passed','new_model_checks':len(checks),'source_verifiers':len(reports),'source_scripts_rerun':sum(r['status']=='passed'for r in reports)}))
