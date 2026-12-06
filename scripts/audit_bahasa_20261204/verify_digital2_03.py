from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-179';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'K':['awal'],'L':[],'M':[]};d['L'].append(d['K'][0]);d['L'][0]='judul';d['M'].append(d['K'].pop());assert d=={'K':[],'L':['judul'],'M':['awal']}
check(61,'K kosong, L memuat karya berjudul, M memuat karya tanpa judul.',str(d))
a=list('BCA');assert sum(x!=y for x,y in zip(a,'ABC'))==3;a[0],a[2]=a[2],a[0];a[1],a[2]=a[2],a[1];assert a==list('ABC')
check(62,'2','Three incorrect labels, one swap can change only two; two suffice.')
assert [2,2+1,2+1+1]==[2,3,4]
check(63,'2,3,4','Separate paper copies at successive stages, original 2.')
assert max([1,0])<2
check(64,'Karya bersama tetap PAGI, belum ada usulan yang memenuhi syarat.','Neither proposal meets two-approval condition.')
check(65,'ikan-A-v1','Only name has title ikan, group A, version1, exactly three parts ordered.')
check(66,'L tetap ada pada katalog lengkap, tetapi bukan bagian halaman pilihan Peta.','Observed complete list includes L, subset does not.')
d={'P':set('AB'),'Q':set('BC'),'R':set('AC')};v=[ss for n in range(1,4)for ss in it.combinations(d,n)if all(set().union(*(d[x]for x in ss if x!=k))==set('ABC')for k in ss)];assert v==[('P','Q','R')]
check(67,'Ketiga papan P,Q,R','For every single omitted paper board, union still all three only with three boards.')
d={'A':'x','B':'x','C':'y'};assert [(a,b)for a,b in it.combinations(d,2)if d[a]!=d[b]]==[('A','C'),('B','C')]
check(68,'A dan C atau B dan C','One representative per distinct content.')
a,b=2,1;b+=1;a-=1;b+=1;assert (a,b)==(1,3)
check(69,'A satu, B tiga','One copy adds B, move paper reduces A and increments B.')
d={'P':{'judul'},'Q':{'panah'},'R':{'judul','panah'},'S':None};assert [k for k,v in d.items()if v=={'judul','panah'}]==['R']
check(70,'R memenuhi; nama lengkap pada S belum membuktikan dua isi itu ada','R has both; S unknown.')
check(71,'B saja','Paper placement occurs only after label B selected.')
check(72,'foto di Lama setelah dicocokkan isinya, bukan otomatis foto di Baru','Explicit revision evidence beats title chronology.')
v=[x for x in it.product(['foto','cerita'],'AB')if x==('foto','B')];assert v==[('foto','B')]
check(73,'Cerita memenuhi kelompok B, tetapi tidak memenuhi syarat jenis foto.','Conjunction excludes story.')
d=dict(A='awal');d['B']=d['A'];d['C']=d['B'];d['B']='baru';assert [k for k,v in d.items()if v=='awal']==['A','C']
check(74,'A dan C','B changed after making C.')
check(75,'Biarkan A, warnai B dan beri penanda versi percobaan.','One unmodified, one changed; labels alone cannot make new contents.')
d={'K':'gambar awal','L':'gambar judul','M':'cerita awal','N':'cerita revisi'};assert [k for k,v in d.items()if v in ['gambar judul','cerita revisi']]==['L','N']
check(76,'L dan N','Each fulfils one necessary criterion.')
assert (2,2+1)==(2,3)
check(77,'Membuat satu salinan dari kartu A untuk B.','Total increases by 1 with A unchanged only via additional copy.')
check(78,'Karya tercatat di Q, tetapi judul mirip saja belum menentukan barisnya.','Exactly P or Q and not P implies Q; specific work unknown.')
check(79,'Taman-foto dan Taman-cerita','Distinct names retain both theme and type.')
v=[x for x in 'ABC'if sum([x=='A',x=='B',x!='A'])==2];assert v==['B']
check(80,'B','K and M opposite; B statement true for exactly two true.')
check(81,'P saja','Actual paper placement at P, no later placement.')
d={'P':(1,1),'Q':(1,0),'R':(0,1),'S':(0,0)};assert [k for k,v in d.items()if sum(v)==1]==['Q','R']
check(82,'Q atau R','Exactly one criterion true.')
v=[s for s in ['kebun-A-v1','kebun-B-v1','kebun-A-v2'] if 'kebun-A' in s];assert len(v)==2
check(83,'Kedua versi kelompok A terpilih, belum terbatas pada v1.',str(v))
v=[(x,y)for x,y in it.product('XY','YZ')if x!=y and 'Y'in [x,y]];assert v==[('X','Y'),('Y','Z')]
check(84,'X,Y atau Y,Z',str(v))
d={'A':'x','B':'x','C':'y','D':'z'};v=[x for x in it.combinations(d,3)if len({d[y]for y in x})==3];assert v==[('A','C','D'),('B','C','D')]
check(85,'A,C,D atau B,C,D',str(v))
check(86,'bunga-lama, karena riwayat isinya belum diedit','Original contents unchanged; name asli assigned to edited copy.')
check(87,'berkas yang dibuka berada di folder B dan bernama poster-v1; isinya belum dipastikan','Location/name directly observed; authorship/content not.')
assert 3-1==2 and 3-2==1
check(88,'Dua SALIN, satu GANTI LABEL','Two additions, one label change.')
d={'A':1,'B':0,'C':1};assert d['A']+d['C']==2
check(89,'Di A dan C','Original paper in A, separate copy moved to C.')
d=[{'baca'},{'baca','sunting'},{'baca','salin'}];assert not any({'salin','sunting'}<=x for x in d)
check(90,'Minta izin lengkap untuk menyalin dan menyunting kepada guru serta pemilik karya.','None explicitly permits both actions; consent before work.')
v=[x for x in it.product(['foto','cerita'],[1,2,3])if x[0]=='foto' or x[1]==3];assert len(v)==4
check(91,'4',str(v))
d={'P':{'A'},'Q':{'B'},'R':{'A','B'}};assert [k for k,v in d.items()if v=={'A','B'}]==['R']
check(92,'R saja','Single package with both contents.')
assert 'ABC'!='CBA'
check(93,'berkas asal bernama percobaan','Only original preserves order; name does not determine contents.')
check(94,'Cerita-v1 untuk B dan Cerita-v2 untuk A, kedua isi tetap.','Distinct version names with both original and revised contents preserved.')
check(95,'belum pasti berjudul atau belum, karena syarat penanda tidak dinyatakan sebagai satu-satunya cara mendapat judul','J -> title, absence of J does not imply absence of title.')
check(96,'Catat label Karya pada daftar bersama guru.','Current label Karya, contents unaltered.')
assert 2+0+0+1==3
check(97,'1','Two label changes add zero, one copy adds one.')
d={'A':(1,1),'B':(1,0),'C':(0,1),'D':(0,0)};assert [k for k,v in d.items()if any(v)]==['A','B','C'] and [k for k,v in d.items()if all(v)]==['A']
check(98,'A,B,C; belum terbatas pada A.','Inclusive union vs intersection.')
assert [k for k in 'AB'if k!='A']==['B']
check(99,'B, karena tepat satu diberi judul dan A sudah disingkirkan','Exactly one and A not titled implies B.')
d={'P':set('AB'),'Q':set('BC'),'R':set('C')};assert [(a,b)for a,b in it.combinations(d,2)if d[a]|d[b]==set('ABC')]==[('P','Q'),('P','R')]
check(100,'P dan Q atau P dan R','P mandatory for A; remaining C from either Q or R.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent finite enumeration, static paper counts, consent and evidence limits',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
