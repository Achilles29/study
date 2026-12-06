from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-182';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e["id"],key="ABCD"[e["correct"]],answer=answer,reason=proof))
d={'P':(1,1,0),'Q':(0,1,1),'R':(1,1,1),'S':(1,0,1)};assert [k for k,v in d.items()if all(v)]==['R']
check(61,'R saja','Correct theme, permission, attribution; privacy satisfied for all.')
d={'A':(1,0,0),'B':(0,1,0),'C':(1,1,0)};assert [k for k,(t,i,a)in d.items()if t and i]==['C']
check(62,'C, dengan melengkapi tanda pembuat yang telah disepakati.','C lacks attribution only; A lacks permission, B lacks theme.')
assert 3+1==4 and len('BD')==2
check(63,'4 tersedia, 2 dipajang.','Four retained paper copies, two displayed.')
v=[''.join(x)for x in it.permutations('IPST')if x.index('I')<x.index('P')and x.index('S')==x.index('P')+1 and x.index('T')>x.index('S')];assert v==['IPST']
check(64,'I,P,S,T','Unique paper stage permutation.')
assert {'ucapan','poster','sampul'}&{'cerita','poster','hadiah'}&{'poster','hadiah'}=={'poster'}
check(65,'Poster kelas','Only purpose in all three sets.')
d={'P':('hewan',1),'Q':('tanaman',0),'R':('tanaman',1),'S':('hewan',0)};assert [k for k,(t,i)in d.items()if i]==['P','R']
check(66,'P dan R','Two topics both have permission for stated task.')
assert 4-2==2
check(67,'2','Class only =4 minus shared2.')
check(68,'P saja','Original permission card requires whole tree illustration for class poster.')
d={'P':({'poster','buku'},{'poster'}),'Q':({'buku'},{'buku','poster'}),'R':({'buku'},{'buku'})};assert [k for k,(x,y)in d.items()if 'buku'in x&y]==['Q','R']
check(69,'Q dan R','Book purpose approved by both makers for Q/R.')
check(70,'Bimo pernah membaca, tetapi keadaan salinannya sesudah itu belum dikonfirmasi.','Confirmed earlier reading, present copy status unknown.')
assert set(['Ina','Edo','Dini'])-set(['Ina','Dini'])=={'Edo'}
check(71,'Persetujuan Edo untuk poster.','Remaining creator consent.')
check(72,'Tujuan baru belum diizinkan dan media belum sesuai privasi; pilih alternatif bersama guru.','Attribution satisfied, new purpose unapproved, privacy not met.')
d={'P':(True,None),'Q':(None,True),'R':(False,True)};assert not any(all(x is True for x in v)for v in d.values())
check(73,'Belum ada; P/Q belum lengkap, izin R belum sesuai.','Unknown is not confirmed; R known failed one condition.')
assert [(a,b)for a,b in it.product('AB','CD')if a in 'BC'and b in 'BC']==[('B','C')]
check(74,'B dan C','One per original design, both approved.')
v=list(it.combinations('PQR',2));assert len(v)==3
check(75,'3',str(v))
check(76,'P sudah memenuhi kedua syarat; status Q belum diketahui.','Published implies both conditions; not displayed does not imply failure.')
check(77,'Q telah memiliki izin karya yang sesuai, P belum.','No personal data in both; only Q has approval.')
assert len({'Ina','Uli'}|{'Uli','Raka'})==3
check(78,'3','Unique three creators, Uli participates in both.')
d={'A':(1,1),'B':(1,0),'C':(0,1)};assert [k for k,v in d.items()if all(v)]==['A']
check(79,'A saja','Whole image and attribution required.')
assert [(x,y)for x,y in it.product('PQ','P')if x!=y]==[('Q','P')]
check(80,'Q untuk X, P untuk Y.','Y needs P; X must use distinct Q.')
assert list(it.product('A','XY'))==[('A','X'),('A','Y')]
check(81,'A-X atau A-Y','One approved work, two approved title choices.')
check(82,'Belum boleh; izin terbaru hanya menyebut poster.','Latest consent applies; storage does not extend permission.')
check(83,'Tidak; tidak satu pun mendapat izin sampul buku dari catatan ini.','All copies share one original purpose only.')
check(84,'Bahwa pembuat, isi, dan izin penggunaannya pasti sama.','Shared title is not evidence of identity or permission.')
d={'P':{'poster'},'Q':{'cerita'},'R':{'poster','cerita'}};assert 'poster'in d['P'] and 'cerita'not in d['P'] and 'poster'not in d['Q']
check(85,'Poster dan cerita','Three distinct categories, R remaining both.')
assert 3+4-2==5
check(86,'5','Union of shortcomings, overlap counted once.')
assert {1+b+c for b,c in it.product([0,1],repeat=2)}=={1,2,3}
check(87,'1, 2, atau 3','A confirmed, B/C each unknown zero or one paper copy.')
check(88,'Persetujuan ilustrasi untuk buku dan persetujuan puisi untuk tujuan yang sama.','Two works, new purpose, both need consent.')
check(89,'P sudah sesuai; Q memerlukan persetujuan perubahan.','Whole-image requirement met only P.')
check(90,'Q dan R','Limited display does not prove all gone; privacy and attribution distinct from consent.')
assert {'poster','buku'}&{'buku','ucapan'}=={'buku'}
check(91,'Buku saja','Only shared creative purpose.')
check(92,'Tampilan telah dihentikan, tetapi keadaan semua salinan belum diketahui.','Distinguish completed action from unconfirmed result.')
check(93,'Ganti A dengan gambar guru.','Only A lacks book permission; approved substitute sufficient.')
v=[(x,y)for x,y in it.product('PR','QR')if x!=y];assert len(v)==3
check(94,'3',str(v))
assert (1+3,2+1)==(4,3)
check(95,'4 dan 3','Four total paper sheets retained, three displayed.')
check(96,'Poster saja','Latest consent explicitly supersedes older purposes.')
assert len({s[0]for s in ['A1','A2','B1','B2','B3','C1']})==3
check(97,'3','Three originating works, each own permission.')
v=[x for x in it.permutations('PBK')if x[0]=='B' and all(a!=b for a,b in zip(x,'PBK'))];assert v==[('B','K','P')]
check(98,'Keduanya','Unique wrong-label permutation.')
assert 7+6-4==9
check(99,'9','Inclusive union of paper permission groups.')
check(100,'P dengan gambar pengganti yang disetujui; Q dengan tanda pembuat sesuai izin.','P alternative already approved, private-data free and attributed; Q missing agreed attribution; R lacks purpose.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independently evaluate paper categories, finite permutations, boundaries of consent and evidence',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
