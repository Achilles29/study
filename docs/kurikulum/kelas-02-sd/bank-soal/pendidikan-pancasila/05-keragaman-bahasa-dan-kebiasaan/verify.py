"""Aspek terhingga dari kasus rekaan; budaya, konteks, dan sikap dibaca manual."""
from collections import deque
from itertools import combinations,permutations,product
checks=[]
def check(n,a,b):
    assert a==b,(n,a,b)
    checks.append(n)
# 62 bahasa langsung bersama pada kemampuan produksi/pemahaman yang disebut.
langs={'Dito':{'J'},'Lala':{'J','I'},'Beni':{'I','S'},'Nenek':{'S'}}
queue=deque([('Dito',['Dito'])]);seen={'Dito'};path=None
while queue:
    n,p=queue.popleft()
    if n=='Nenek':path=p;break
    for nxt in langs:
        if nxt not in seen and langs[n]&langs[nxt]:seen.add(nxt);queue.append((nxt,p+[nxt]))
check(62,(path,len(path)-2),(['Dito','Lala','Beni','Nenek'],2))
# 63 dua syarat relatif terhadap mulai bermain, bukan satu urutan tunggal.
valid=[p for p in permutations('KAM')if p.index('K')<p.index('M')and p.index('A')<p.index('M')]
check(63,set(valid),{tuple('KAM'),tuple('AKM')})
# 64 adanya satu contoh tidak menggambar membantah semua sama pada atribut itu.
check(64,(all([1,1,0]),len(set([1,1,0]))),(False,2))
# 65 dua konteks jelas, satu tanpa konteks masih punya setidaknya dua kemungkinan.
meaning={'I':'fruit','S':'invite'}
worlds=[{'A':meaning['I'],'B':meaning['S'],'C':meaning[c]}for c in 'IS']
projection={col:{w[col]for w in worlds}for col in 'ABC'}
check(65,projection,{'A':{'fruit'},'B':{'invite'},'C':{'fruit','invite'}})
# 67 rentang tersedia dibanding durasi utuh.
check(67,((15*60+20)-(15*60+10),15-10),(10,5))
# 75 dua fungsi berbeda dan dua bahasa berbeda sekaligus.
items={1:('S','permisi'),2:('S','silakan'),3:('J','thanks'),4:('J','permisi')}
check(75,[c for c in combinations(items,2)if len({items[k][0]for k in c})==2 and {items[k][1]for k in c}=={'permisi','thanks'}],[(1,3)])
# 77 tiap catatan satu nilai informasi; boleh dipakai bersama pada nilai yang sama.
groups=[{'1m','2m'},{'1s','2s'},{'3s'}]
notes=[]
for g in groups:
    for n in range(1,len(g)+1):notes.extend(map(set,combinations(g,n)))
goal=set().union(*groups)
minimum=min(n for n in range(1,len(notes)+1)if any(set().union(*c)==goal for c in combinations(notes,n)))
check(77,minimum,3)
# 78 dua pasangan fungsi, terima kasih ditempatkan dahulu.
check(78,len([p for p in permutations('ABCD')if set(p[:2])==set('AB')and set(p[2:])==set('CD')]),4)
# 80 empat penutur, tiga keluarga, dua keluarga memberi waktu.
family={'Nara':1,'Lala':1,'Seno':2,'Rani':3}
known_time={'Nara':'sore','Lala':'sore','Seno':'malam'}
check(80,(len(family),len(set(family.values())),len({family[n]for n in known_time})),(4,3,2))
# 83 penggabungan identik pada tiga bidang, sumber tetap dua.
entries={1:('mangga','S','silakan','Rani'),2:('mangga','I','fruit','Seno'),3:('punten','S','permisi','Nara'),4:('mangga','S','silakan','Lala')}
check(83,[c for c in combinations(entries,2)if entries[c[0]][:3]==entries[c[1]][:3]],[(1,4)])
check(83,{entries[n][3]for n in(1,4)},{'Rani','Lala'})
# 85 masing-masing pilihan memeriksa waktu, satu panggung, dan izin benda Fara.
plans=[(6,1,True),(7,1,False),(8,1,True),(2,3,True)]
check(85,[i for i,(time,concurrent,permit)in enumerate(plans)if time<=6 and concurrent<=1 and permit],[0])
# 87 satu pilihan berbeda per keluarga, dua petunjuk tetap.
valid=[]
for p,q,r in permutations(['read','garden','sing']):
    if r=='read'and p!='garden':valid.append((p,q,r))
check(87,valid,[('sing','garden','read')])
# 89 cakupan empat pendengar oleh versi bahasa, minimum dua dan unik pada daftar ini.
listeners=[{'J'},{'S'},{'J','I'},{'S','I'}]
feasible=[]
for n in range(1,4):
    for c in combinations('JSI',n):
        if all(set(c)&x for x in listeners):feasible.append(set(c))
check(89,[s for s in feasible if len(s)==min(map(len,feasible))],[{'J','S'}])
# 92 produksi kedua arah dibanding pemahaman penerimanya, bukan satu bahasa ujaran sama.
speak={'Nenek':{'J'},'Rani':{'I'}};understand={'Nenek':{'J','I'},'Rani':{'I','J'}}
check(92,[(n,r)for n in speak['Nenek']for r in speak['Rani']if n in understand['Rani']and r in understand['Nenek']],[('J','I')])
# 95 satuan berbeda: kartu empat, nama bahasa tiga, fungsi dua.
cards=[('J','thanks'),('I','thanks'),('S','pass'),('I','pass')]
check(95,(len(cards),len({x for x,y in cards}),len({y for x,y in cards})),(4,3,2))
# 97 dasar tawar dengan tambahan per porsi dapat memberi1/0; dasar sudah pedas tidak.
possible=[]
for base in(0,1):
    for a,b in product((0,1),repeat=2):
        outcome=(max(base,a),max(base,b))
        if outcome==(1,0):possible.append((base,a,b))
check(97,possible,[(0,1,0)])
# 98 dua kartu kebutuhan, A0/C1; tepat salah satu B/D perlu bantuan.
worlds=[x for x in product((0,1),repeat=4)if sum(x)==2 and x[0]==0 and x[2]==1]
check(98,set(worlds),{(0,0,1,1),(0,1,1,0)})
# 99 jejak dua pelapor berujung pada satu sumber.
parent={'Nara':'Buku P','Lala':'Nara'}
def root(n):
    while n in parent:n=parent[n]
    return n
check(99,{root('Nara'),root('Lala')},{'Buku P'})
# 100 periksa seluruh satu perpindahan, target urutan penuh1–5.
initial=[1,2,5,3,4];target=[1,2,3,4,5];valid=[]
for start in range(5):
    for end in range(5):
        moved=initial.copy();v=moved.pop(start);moved.insert(end,v)
        if moved==target:valid.append((start,end))
check(100,valid,[(2,4)])
print(str(len(set(checks)))+' aspek soal lulus: '+','.join(map(str,sorted(set(checks)))))
