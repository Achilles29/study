"""Aspek terhingga untuk mendampingi pembacaan manual seluruh soal."""
from itertools import combinations,permutations,product
from collections import deque
checks=[]
def check(n,a,b):
    assert a==b,(n,a,b)
    checks.append(n)
initial={'Ayu':1,'Beni':2,'Cici':3,'Dito':4,'Eka':5,'Fani':6}
def swap(m,a,b):
    r=m.copy();r[a],r[b]=r[b],r[a];return r
# 61 satu pertukaran menjaga tiga kebutuhan baris depan.
valid=[]
for a,b in combinations(initial,2):
    s=swap(initial,a,b)
    if all(s[n]<=3 for n in ['Ayu','Beni','Eka']):valid.append({a,b})
check(61,valid,[{'Cici','Eka'}])
# 63 dua jenis bukti: alasan sendiri dan penerapan pada kasus baru.
evidence={'A':set(),'B':{'reason'},'C':{'transfer'}}
check(63,[pair for pair in combinations(evidence,2)if set().union(*(evidence[k]for k in pair))=={'reason','transfer'}],[('B','C')])
# 64 dua gelombang, satu pergantian, bukan dua.
check(64,((6+3-1)//3*2+1,2+1+2+1),(5,6))
# 67 pertanyaan berbeda P tetap terpisah dari penjelasan bersama Q/R.
check(67,(1+2,1+2+2),(3,5))
# 68 nama keempat dapat lama atau baru, bukan empat orang pasti.
check(68,{len({'Ayu','Beni',last})for last in ['Ayu','Beni','Cici']},{2,3})
# 69 penggunaan berselang: tiga murid0–3; guru0–2; D2–5.
uses=[('A',0,3),('B',0,3),('C',0,3),('guru',0,2),('D',2,5)]
load=[sum(start<=t<end for _,start,end in uses)for t in range(5)]
check(69,(max(load),max(end for n,_,end in uses if n!='guru')),(4,5))
# 70 batas kapasitas dan biaya sebelum jumlah kesukaan.
proposals={'P':(5,7,4),'Q':(4,5,5),'R':(5,6,3)}
check(70,[k for k,(cap,cost,likes)in proposals.items()if cap>=5 and cost<=6],['R'])
# 71 giliran kedua A muncul sebelum giliran pertama B.
sequence=['Ayu','Cici','Ayu','Beni']
check(71,sequence.index('Beni')<sequence.index('Ayu',1),False)
# 73 tiga penanda menunjuk satu murid sama; saran umum tidak menunjuk murid.
seat_reverse={v:k for k,v in initial.items()}
check(73,(seat_reverse[5],seat_reverse[3+2]),('Eka','Eka'))
# 74 dua kriteria terbukti; kriteria ketiga Eko belum diketahui.
check(74,(sum([1,1,0]),{1+1+x for x in(0,1)}),(2,{2,3}))
# 76 C belum diketahui, D bersyarat tanpa nama tetapi berkas bernama.
approval={'Ayu':True,'Beni':True,'Cici':None,'Dito':False}
check(76,{k for k,v in approval.items()if v is not True},{'Cici','Dito'})
# 78 terapkan pertukaran kedua ke keadaan baru.
s=swap(swap(initial,'Eka','Cici'),'Cici','Dito')
check(78,(s['Eka'],s['Cici'],s['Dito']),(3,4,5))
# 80 semua urutan empat layanan guru; percobaan mandiri punya jeda3.
best=999;best_orders=[]
for order in permutations(['exA','exB','ckA','ckB']):
    if any(order.index('ex'+n)>order.index('ck'+n)for n in 'AB'):continue
    now=0;finished={}
    for job in order:
        n=job[-1]
        if job[:2]=='ex':now+=2;finished['ex'+n]=now
        else:now=max(now,finished['ex'+n]+3)+1
    if now<best:best=now;best_orders=[order]
    elif now==best:best_orders.append(order)
check(80,best,8)
# 82 pemeriksaan lengkap dan nama belum sekaligus terpenuhi.
check(82,[k for k,complete,named in [('P',1,0),('Q',0,1)]if complete and named],[])
# 83 kapasitas buku kecil2 dan salinan besar1 dapat melayani3.
check(83,(2+1,1<=1),(3,True))
# 84 nama sendiri ambigu, nama+kelas membedakan sasaran.
people=[('Nia','2A'),('Nia','2B')]
check(84,([p for p in people if p[0]=='Nia'],[p for p in people if p==('Nia','2A')]),(people,[('Nia','2A')]))
# 86 semua urutan tiga kelompok tetap mempunyai dua pergantian.
durations={'P':3,'Q':2,'R':2}
check(86,{sum(durations[k]for k in p)+len(p)-1 for p in permutations(durations)},{9})
# 87 dua lengkap dan Ctidak lengkap menentukan A/B.
check(87,[x for x in product((0,1),repeat=3)if sum(x)==2 and x[2]==0],[(1,1,0)])
# 92 seluruh diskusi harus berada pada rentang izin.
check(92,(9*60+25+10,9*60+30-10),(9*60+35,9*60+20))
# 93 dua pertukaran Beni/Eka saling membatalkan, Ayu/Dito tetap berubah baris.
s=initial.copy()
for a,b in [('Ayu','Dito'),('Beni','Eka'),('Beni','Eka')]:s=swap(s,a,b)
check(93,[n for n in initial if (initial[n]<=3)!=(s[n]<=3)],['Ayu','Dito'])
# 95 tiga faktor: bentuk besar, versi akhir, akses suara Beni.
plans=[('big','final','text'),('big','old','text'),('small','final','audio'),('small','old','text')]
check(95,[i for i,(size,version,mode)in enumerate(plans)if version=='final'and size=='big'and mode=='text'],[0])
# 96 satu label yang muncul dua kali bukan dua benda; guru memakai C.
check(96,((set('ABC')|set('CDE'))-{'C'},len((set('ABC')|set('CDE'))-{'C'})),(set('ABDE'),4))
# 97 BFS seluruh cakupan enam pasangan anak/alat, satu anak dan satu alat per putaran.
pairs=list(product('ABC','bg'))
rounds=[]
for count in(1,2):
    for inds in combinations(range(6),count):
        chosen=[pairs[i]for i in inds]
        if len({a for a,b in chosen})==count and len({b for a,b in chosen})==count:
            rounds.append(sum(1<<i for i in inds))
queue=deque([(0,0)]);seen={0};answer=None
while queue:
    state,steps=queue.popleft()
    if state==63:answer=steps;break
    for action in rounds:
        nxt=state|action
        if nxt not in seen:seen.add(nxt);queue.append((nxt,steps+1))
check(97,answer,3)
print(str(len(set(checks)))+' aspek soal lulus: '+','.join(map(str,sorted(set(checks)))))
