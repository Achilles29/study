from pathlib import Path
import csv,json,itertools,functools,collections
p=(Path(__file__).resolve().parents[1]/'docs/kurikulum/pengayaan-sd/kelas-03-sd/bank-soal/informatika-dan-literasi-digital/04-mengecek-informasi-dan-sumber');rows=list(csv.DictReader((p/'impor.csv').open(encoding='utf-8-sig')));checks={}
def ck(n,v,e,prefix):
 assert v==e,(n,v,e)
 q=rows[n-1];assert q[q['kunci'].lower()].startswith(prefix),(n,q[q['kunci'].lower()],prefix)
 checks[n]={'result':v,'expected':e}
def subsets(xs):
 for n in range(len(xs)+1):yield from itertools.combinations(xs,n)
parents={'P':[],'Q':[],'R':['P'],'S':['R','Q']}
def roots(n):return {n} if not parents[n] else set().union(*(roots(x) for x in parents[n]))
ck(61,sorted(k for k in parents if not parents[k]),['P','Q'],'P dan Q')
def open_hour(day):return 10 if day==7 else 8
ck(62,(5<=7<=12,9<open_hour(7)),(True,True),'belum buka pada 09.00')
ck(63,(3*8,5*4),(24,20),'bagian berhasil A lebih besar')
reports={'P':('Rani','Timur',0),'Q':('Rani','Timur',0),'R':('Bima','Barat',0),'S':('Sari','Timur',-1),'T':('Tono','Timur',0)}
valid=[]
for a,b in itertools.combinations(reports,2):
 x,y=reports[a],reports[b]
 if x[0]!=y[0] and x[1:]==y[1:]==('Timur',0):valid.append((len(set((a,b))^{'Q','R'})//2,(a,b)))
ck(64,min(valid),(1,('Q','T')),'ganti R dengan T')
worlds=[(True,True,c) for c in (False,True)]
ck(65,[[x[i] for x in worlds] for i in range(3)],[[True,True],[True,True],[False,True]],'A dan B diperiksa')
possible=[n for n in range(4,11) if any(sum(xs)==10 for xs in itertools.product((1,2),repeat=n))]
ck(66,(min(possible),max(possible)),(5,10),'5 sampai 10')
ck(67,len({1,2,3,4}|{3,4,5}),5,'sedikitnya 5 buku')
people68={'Ana':(True,False),'Beni':(False,True),'Cici':(True,True)}
ck(68,[k for k,(returned,valid) in people68.items() if (returned or valid) and not(returned and valid) and not valid],['Ana'],'Ana saja')
pots=[('white','shade'),('black','window')];byplace=[place=='window' for color,place in pots];bycolor=[color=='white' for color,place in pots]
ck(69,(byplace,bycolor),([False,True],[True,False]),'A tidak berhasil, B berhasil')
ck(70,(max(9*60+10,9*60+15),min(9*60+20,9*60+25)),(555,560),'sesudah 09.15 dan sebelum 09.20')
ck(71,(4+2,4*6+2*3),(6,30),'enam kotak dan 30 buku')
u=set(range(9));date=set(range(6));inter=[len(date&set(x)) for x in itertools.combinations(u,5)]
ck(72,min(inter),2,'2 kartu; belum menjamin')
counts=[4+x for x in range(5)];ck(73,(min(counts),max(counts),any(x>=5 for x in counts),all(x>=5 for x in counts)),(4,8,True,False),'belum pasti; jumlah hadir dapat 4 sampai 8')
origins74={'P':'observation1','Q':'observation1','R':'observation1','S':'observation2'};conditions74={'P':('type1','initial-count1'),'S':('type2','initial-count2')}
ck(74,(len({origins74[k] for k in 'PQR'}),conditions74['P']==conditions74['S']),(1,False),'tiga tulisan satu asal')
@functools.lru_cache(None)
def depth(states):
 if len(states)==1:return 0
 ans=99
 for yes in ({'L'},{'M'}):
  a=tuple(x for x in states if x in yes);b=tuple(x for x in states if x not in yes)
  if a and b:ans=min(ans,1+max(depth(a),depth(b)))
 return ans
ck(75,depth(('K','L','M')),2,'paling banyak dua pemeriksaan')
screens=[('A',1),('B',1),('A',1),('C',0),('D',1),('B',1)];unique=dict(screens)
ck(76,(len(unique),sum(unique.values()),len(unique)-sum(unique.values())),(4,3,1),'empat anak berbeda; tiga memuji')
ck(77,(14>11,14-8,11-3),(True,6,8),'akhir P lebih tinggi')
s={'P':14};s['Q']=s['P'];s['P']=12;s['R']=s['Q'];s['Q']=s['P']
ck(78,(s['Q'],s['R']),(12,14),'Q 12 dan R 14')
properties={'P':(1,0),'Q':(0,1),'R':(1,1),'S':(0,0)};listed={'P':True,'Q':False,'R':False,'S':False}
ck(79,[k for k,v in properties.items() if all(v)!=listed[k]],['P','R'],'P dan R')
truths={n:sum((n>=7,n==7,n!=6)) for n in (6,7,8)};ck(82,[n for n,v in truths.items() if v==2],[8],'8 pensil')
coverage={'A':({'K','L'},4),'B':({'L','M'},4),'C':({'K'},1),'D':({'M'},1)}
solutions=[(sum(coverage[k][1] for k in z),list(z)) for z in subsets(coverage) if set().union(*(coverage[k][0] for k in z))>={'K','L','M'}]
ck(83,sorted(x for x in solutions if x[0]==min(a[0] for a in solutions)),[(5,['A','D']),(5,['B','C'])],'5 menit')
@functools.lru_cache(None)
def reads(high,left):
 if high>=6 or high+left<6:return 0
 return 1+max(reads(high+1,left-1),reads(high,left-1))
ck(84,reads(4,4),4,'4 label tambahan')
red={'x','a','b','c'};blue={'x','d','e'};ck(85,len(red|blue),6,'kartu A')
valid86=[name for name,start,end in [('P',0,30),('V',31,99)] if start<=33<=end];ck(86,valid86,['V'],'V sesuai pembaruan')
# Relative day markers: June30=30,July1=31,July3=33; reupload lacks a new mandate.
ck(87,[rain and wind for rain,wind in [(1,0),(0,1)]],[False,False],'keliru: pada kedua waktu')
ck(88,(12-9,9-8,12-8),(3,1,4),'jumlah buku naik 3')
flowers=[2,3,4];missing=15-sum(flowers);ck(89,(missing,all(x>=3 for x in flowers+[missing])),(6,False),'angka tertutup 6; klaim')
people={'P':(-1,2),'Q':(0,3)};ck(90,(sum(month==0 for month,n in people.values()),sum(n for month,n in people.values())),(1,5),'1 pengunjung baru')
arrival92=[10*60+20-60+35,11*60+10-60+35];timeleft92=[11*60-x for x in arrival92]
events91=[(9*60,8),(10*60+30,10)];state91=[n for time,n in events91 if time<=10*60][-1];ck(91,state91,8,'pukul 10.00 ada 8 judul')
ck(92,(arrival92,timeleft92,[i for i,n in enumerate(timeleft92) if n>=30]),([595,645],[65,15],[0]),'P saja; tiba 09.55')
links={'P':['Q','T'],'Q':['R'],'R':['S'],'S':[],'T':[]};values={'P':8,'Q':8,'R':9,'S':9,'T':8};todo=['R']
while todo:
 node=todo.pop();values[node]=8;todo+=links[node]
ck(93,values,dict.fromkeys('PQRST',8),'R, lalu koreksi')
ck(94,(6+3,6-2+3),(9,7),'ada 9 kejadian')
history={1:7};history[5]=history[1]+2;history[8]=history[5]-1;ck(95,[history[x] for x in (1,5,8)],[7,9,8],'7, 9, 8 petak')
ck(96,(6//2,4//1),(3,4),'A 3 cm, B 4 cm')
locations=['aula','kelas','taman'];truth={x:sum((x!='taman',x=='kelas',x!='aula')) for x in locations}
ck(97,[x for x in locations if truth[x]==2],[],'tidak ada lokasi yang memenuhi')
attrs={'P':('kacang',3,4),'Q':('jagung',3,5),'R':('kacang',4,4),'S':('kacang',3,5)}
ck(98,[list(z) for z in itertools.combinations(attrs,2) if attrs[z[0]]==attrs[z[1]]],[],'tidak ada satu penggantian')
# X alone is not guaranteed; Y alone gives authenticity, not location. Z always takes three.
plans={'Z':max([3,3]),'Y then X or Z':max([3+1,3+3])};ck(99,min(plans,key=plans.get),'Z','Z saja, 3 menit')
records={'P':('p',0,True),'Q':('p',0,True),'R':('r',-1,True),'S':('s',0,False)}
def confirmed(recs):return len({origin for origin,day,read in recs.values() if day==0 and read})>=2 and all(read for _,_,read in recs.values())
before=confirmed(records);records['S']=('s',0,True);ck(100,(before,confirmed(records)),(False,True),'belum lengkap sebelum S')
print(json.dumps({'checks':len(checks),'question_numbers':list(checks),'results':checks,'scope':'Bounded aspects of specified fictional scenarios only; other claims, language and distractors require semantic reading.'},ensure_ascii=False))
