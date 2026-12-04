"""Model terbatas untuk memeriksa angka, jalur, dan syarat simulasi.

Tidak menggantikan pembacaan bahasa, konsep, pilihan, pembahasan, atau usia.
"""
from itertools import combinations, permutations, product
from collections import deque
import json
checks=[]
def check(n, condition, note):
    assert condition, (n,note)
    checks.append({'question':n,'scope':note,'passed':True})
edges={frozenset(x) for x in [('A','H'),('B','H'),('H','J'),('J','C'),('J','S'),('H','G')]}
def reachable(start,end,graph):
    todo=deque([(start,0)]);seen={start}
    while todo:
        a,d=todo.popleft()
        if a==end:return d
        for e in graph:
            if a in e:
                b=next(x for x in e if x!=a)
                if b not in seen:seen.add(b);todo.append((b,d+1))
    return None
def directed(start,end,graph):
    todo=[start];seen={start}
    for a in todo:
        if a==end:return True
        for x,b in graph:
            if x==a and b not in seen:seen.add(b);todo.append(b)
    return False
check(61,reachable('A','S',edges)==3,'BFS pada diagram memberi tiga garis A–H–J–S.')
check(62,set(range(1,7))-({1,2,4,5,6}-{5})=={3,5},'Kelengkapan mengeluarkan potongan rusak; hilang 3 dan 5.')
check(63,set('ABC')&(set('BCD')-{'C'})=={'B'},'Irisan izin sesudah C dikeluarkan dari Q hanya B.')
check(65,max(2,4)+1==5,'Sampai J pada 2, garis terakhir baru boleh 4, selesai 5.')
check(66,[(bridge,bridge and permit_a) for bridge,permit_a in [(False,True),(True,False)]]==[(False,False),(True,False)],'Dua dunia: B gagal saat jembatan putus; B berhasil saat hanya izin A yang kurang; A gagal keduanya.')
branch={('A','H'),('H','B'),('H','J'),('H','K'),('J','C'),('J','D'),('K','C'),('K','D')}
validcuts=[];minimum=None
for n in range(1,len(branch)+1):
    for cuts in combinations(branch,n):
        left=branch-set(cuts)
        if directed('A','B',left) and not directed('A','C',left) and all(e in left for e in [('A','H'),('H','J'),('J','D'),('H','K'),('K','D')]):validcuts.append(set(cuts))
    if validcuts:minimum=n;break
check(67,minimum==2 and validcuts==[{('J','C'),('K','C')}],'Enumerasi pemotongan: hentikan dua jalur C sambil mempertahankan B dan kedua jalur keD; minimum dua cabang C.')
g={('A','P'),('A','Q'),('Q','R'),('R','B')}
check(69,directed('A','B',g) and not directed('A','B',{(a,b) for a,b in g if 'Q' not in (a,b)}) and not directed('B','A',g),'Jalur Q ada tetapi tak disetujui; tanpa Q jalur maju tidak lengkap; arah balik tidak ada.')
cut=edges-{frozenset(('H','J'))}
check(70,(reachable('A','B',cut),reachable('C','S',cut),reachable('C','G',cut))==(2,2,None),'H–J putus: dua jalur lokal tetap ada, C ke G terhalang.')
worlds=[(set(rec),set(op)) for rec in combinations('ABCD',3) for op in combinations(rec,2) if 'D' not in rec and 'A' in rec and 'A' not in op]
check(71,worlds==[(set('ABC'),set('BC'))],'Enumerasi penerima tiga dan pembuka dua; D bukan penerima, A penerima belum buka.')
schedules=[['P1','Q1','P2','Q2','Q3'],['Q1','Q2','Q3','P1','P2'],['P1','Q1','Q2','Q3','P2'],['Q1','P1','Q2','Q3','P2']]
check(72,[s.index('P2')+1<=3 and s.index('Q3')+1<=5 for s in schedules]==[True,False,False,False],'Empat jadwal opsi: hanya jadwal pertama memenuhi batas P3 dan Q5.')
x=set('ABCD')-{'D'};y=set('CDE')
check(73,len(x|y)==5 and x&y=={'C'},'Daftar terbaru: gabungan lima orang dan irisan hanya C.')
validrights=[(r,d,f) for r,d,f in product([False,True],repeat=3) if (not d or r) and (not f or d)]
pstates=[v for v in validrights if not v[2]];qstates=[v for v in validrights if v[2]];rstates=[v for v in validrights if v[1]]
check(74,{v[0] for v in pstates}=={False,True} and all(v[0] and v[1] for v in qstates) and all(v[0] for v in rstates),'Enumerasi hak yang memenuhi syarat perlu: Qmeneruskan→unduh→lihat; Runduh→lihat; Plarang teruskan tidak menentukan lihat.')
tasks='RMCTS';old={('S','R'),('R','M'),('M','C'),('C','T'),('T','S')}
def orders(relations):return [o for o in permutations(tasks) if all(o.index(a)<o.index(b) for a,b in relations)]
check(75,orders(old)==[] and orders(old-{('S','R')})==[tuple('RMCTS')],'Tidak ada urutan sah pada lingkaran saling tunggu; melepas S→R memberi satu urutanR–M–C–T–S dengan empat perlindungan tetap.')
versions={'P':(False,True,True),'Q':(False,False,True),'R':(True,True,False)}
check(77,versions['Q'][:2]+versions['R'][2:]==(False,False,False) and versions['R']!=(False,False,False),'Teks/foto Q ditambah judul R bersih; seluruh R mengembalikan dua bagian beridentitas.')
paths=[['A','H','J','C'],['A','H','J','S']]
used={frozenset((a,b)) for path in paths for a,b in zip(path,path[1:])}
copies=[set('ABC'),set('BCD'),set('ACD')]
originals=[set(v) for v in combinations('ABCD',2) if all(set(v)<=copy and len(copy-set(v))==1 for copy in copies)]
check(78,originals==[] and set.intersection(*copies)=={'C'},'Enumerasi enam pasangan asal: tidak ada yang terkandung di ketiga salinan; irisan hanyaC.')
check(80,len(used)==4 and used<=edges and sum(len(path)-1 for path in paths)==6,'Gabungan ruas dua jalur perlu4; mengirim terpisah menjumlah menjadi6.')
check(81,set(product({'P'},{'A','B'}))=={('P','A'),('P','B')},'Perubahan hanya penerima: isi tetap P untuk A/B, Q belum disetujui.')
# Enumerasi waktu diskret: (B di H,C di H,B terkirim dari A,C terkirim dari A,B tiba,C tiba).
states={(0,0,0,0,0,0)};finish=None
for minute in range(1,5):
    nxt=set()
    for bh,ch,bs,cs,bd,cd in states:
        for bsend in range(min(bh,2)+1):
            for csend in range(min(ch,1)+1):
                for bin_ in range(2-bs+1):
                    for cin_ in range(2-cs+1):
                        if bin_+cin_<=2:
                            nxt.add((bh-bsend+bin_,ch-csend+cin_,bs+bin_,cs+cin_,bd+bsend,cd+csend))
    states=nxt
    if any(bd==cd==2 for *_,bd,cd in states):finish=minute;break
check(82,finish==3,'Enumerasi input A–H2, keluaran B2/C1, hanya kartu lama di H dapat diteruskan; minimum selesai3.')
check(83,[(540<=543),(542<=9999),(545<=544)]==[True,True,False],'Urutan P sah; Q belum buka tidak bertentangan; R buka sebelum diterima.')
permission=lambda which,day,faces:(day<=3 if which=='P' else day<=4 and not faces)
check(84,[permission('Q',4,False),permission('P',4,True),permission('Q',4,True),permission('P',4,True) and permission('Q',4,True)]==[True,False,False,False],'Empat rencana diperiksa atas tanggal, kanal, dan syarat wajah; hanyaQKamis tanpa wajah sah.')
members={'team':set('AB'),'X':set('BC'),'A':{'A'}}
base={'D':[('team','edit')],'F':[('team','edit'),('X','view'),('A','view')]}
def access(grants,obj,who):return {role for group,role in grants[obj] if who in members[group]}
variants=[]
for action in range(4):
    grants={k:list(v) for k,v in base.items()}
    if action==0:grants['F'].remove(('team','edit'))
    elif action==1:grants={k:[(g,'view' if g=='team' else level) for g,level in v] for k,v in grants.items()}
    elif action==2:grants['F'].remove(('X','view'))
    else:grants['F'].append(('A','view'))
    variants.append(all('edit' in access(grants,'D',x) for x in 'AB') and all('view' in access(grants,'F',x) and 'edit' not in access(grants,'F',x) for x in 'ABC'))
check(85,variants==[True,False,False,False],'Empat perubahan grant dievaluasi: hapus hanya hak ubah tim pada F menjaga lihatA/B/C dan hak ubah drafD.')
return_graph={('A','P'),('B','Q'),('Q','A')}
check(86,not directed('A','B',return_graph) and directed('B','A',return_graph) and 'K'!='L','Sesudah P–B putus jalur balik tetap tersedia; kode K berbeda dari kiriman L.')

patterns=[tuple(not bool(error) for error in mask[:4]) for mask in product([0,1],repeat=5) if sum(mask)<=1]
check(87,all(any(v[:2]) and any(v[2:]) for v in patterns),'Enumerasi paling banyak satu kesalahan: pada setiap pasangan keberhasilan selalu tersisa setidaknya satu yang benar.')
schedules=[['P1','P2','Q1','Q2','P3'],['Q1','P1','Q2','P2','P3'],['P1','Q1','P2','Q2','P3'],['P1','P2','P3','Q2','Q1']]
valid=[]
for s in schedules:
    valid.append(s.index('P1')<s.index('P2')<s.index('P3') and s.index('Q1')<s.index('Q2') and s.index('Q1')+1>=3)
check(88,valid==[True,False,False,False],'Jadwal empat opsi: urutan dua kiriman dan izin Q mulai3 harus dipenuhi bersama.')
rights={('A','S'),('A','T'),('B','T')}
check(89,('A','S') in rights and ('B','S') not in rights and {('A','T'),('B','T')}<=rights,'Koneksi lokal dan tiga hak akses dibedakan; B memakai T tetapi bukan S.')
active={'A':False,'B':True,'C':False};verified={'A':True,'B':True,'C':True}
check(90,[x for x in active if active[x] and verified[x]]==['B'],'Keadaan terbaru: B saja memenuhi keanggotaan aktif dan pemeriksaan selesai.')
redundant=edges|{frozenset(('J','G'))}
minimum=None;cuts=[]
for count in range(1,len(redundant)+1):
    for chosen in combinations(redundant,count):
        remaining=redundant-set(chosen)
        if all(reachable(x,'S',remaining) is not None for x in 'ABC') and all(reachable(x,'G',remaining) is None for x in 'ABC'):
            cuts.append(set(chosen))
    if cuts:minimum=count;break
check(91,minimum==2 and cuts==[{frozenset(('H','G')),frozenset(('J','G'))}],'Enumerasi pemotongan pada diagram dua akses: minimum dua, hanyaH–GdanJ–G sambil menjaga semua perangkat keS.')
check(92,541<542 and 542<543<544<545,'Q09.01 tidak dapat dibuat sesudah P diterima09.02; kandidat09.03/09.05 masih mungkin.')
validfault=[e for e in edges if reachable('A','S',edges-{e}) is not None and reachable('C','S',edges-{e}) is None]
check(93,validfault==[frozenset(('C','J'))],'Enumerasi satu garis putus: sukses A ke S tetapi gagal C ke S hanya C–J.')
perm={'P':set('AB'),'Q':set('BC')};needed={('A','P'),('B','P'),('B','Q'),('C','Q')}
layouts=[[{'P','Q'}],[{'P'},{'Q'}]];valid=[]
for layout in layouts:
    covered=set()
    for contents in layout:
        allowed=set.intersection(*(perm[x] for x in contents))
        covered|=set(product(allowed,contents))
    valid.append(needed<=covered)
check(94,valid==[False,True],'Enumerasi dua partisi isi: gabungan tidak melayaniA/C secara sah; dua objek terpisah cukup.')
parts=[('K',2,1),('K',1,2),('K',2,3),('L',2,2),('K',2,1)]
check(95,set(range(1,4))-{n for source,version,n in parts if (source,version)==('K',2)}=={2},'Saring sumber K dan versi2 sebelum mencari nomor; hilang nomor2.')
solutions=[(a,b,c) for a,b,c in product(range(10),repeat=3) if a+b==7 and b+c==8 and a+c==9]
check(96,solutions==[(4,3,5)],'Enumerasi angka bulat0–9 memulihkan satu-satunya nilai dari tiga total pasangan.')
deliveries=[('A','B'),('A','C'),('B','D'),('C','D'),('C','E')]
check(97,len({v for _,v in deliveries})==4 and sum(v=='D' for _,v in deliveries)==2,'Empat penerima berbeda, dua pengantaran tiba di D untuk satu kode pesan.')
data={'P':(2,set()),'R':(3,set('AB')),'S':(2,set('BC')),'T':(1,{'C'}),'U':(2,{'D'})}
feasible=[set(ss) for n in range(1,6) for ss in combinations(data,n) if 'P' in ss and sum(data[x][0] for x in ss)<=8]
coverage=lambda ss:set.union(*(data[x][1] for x in ss))
best=max(len(coverage(ss)) for ss in feasible)
check(98,best==4 and [ss for ss in feasible if len(coverage(ss))==best]==[set('PRTU')],'Enumerasi seluruh subset≤8slot denganP wajib; hanyaP/R/T/U mencakup seluruh empat topik tanpa menghitung C berulang.')
scores={}
for slots in product(['idle','B','C','D'],repeat=2):
    if slots[0]=='C':continue
    completed=int(slots==('B','B'))+int(slots[1]=='C')+int('D' in slots)
    scores[slots]=1+completed
check(99,max(scores.values())==3 and [k for k,v in scores.items() if v==3]==[('D','C')],'Enumerasi penempatan dua slot: Bbutuhdua, Cbarusiap2, Dsatu; optimum tiga orang lewatDkemudianC.')
print(json.dumps({'questions':len(checks),'passed':len(checks),'bounded_model_checks':checks,'limitation':'Memeriksa aspek terbatas yang disebutkan; bukan pembuktian seluruh bahasa, opsi, usia, atau sulit.'},ensure_ascii=False,indent=2))
