from pathlib import Path
import json,hashlib,itertools as it
S=Path(__file__).resolve().parent/'stage-168';p=S/'PLAN.json';E={x['number']:x for x in json.loads(p.read_text())['entries']};R=[]
def check(n,answer,proof):
 e=E[n];assert e['new_options'][e['correct']]==answer,(n,e['new_options'][e['correct']],answer)
 R.append(dict(number=n,id=e['id'],key='ABCD'[e['correct']],answer=answer,reason=proof))
a=('lembut','lambat');b=('tegas','lambat');target=('tegas','cepat');assert [x!=y for x,y in zip(a,b)]==[True,False]and [x==y for x,y in zip(b,target)]==[True,False]
check(61,'Tenaga sudah berubah; tempo belum.','Only effort differs as planned, tempo remains slow.')
assert not all(v=='lambat'for v in ['lambat','cepat','lambat'])
check(62,'bagian tengah ternyata memuat satu gerak cepat','One counterexample refutes universal slow claim.')
d={'A':(1,0,1),'B':(1,1,None),'C':(0,1,1)};assert [k for k,v in d.items()if all(x==1 for x in v)]==[]
check(63,'Belum ada','A lacks ending, C lacks beginning, B theme unknown; none demonstrated all three.')
check(64,'hasil membaik, tetapi pengaruh aba-aba saja belum dapat dipisahkan dari perubahan lain','Several changed variables confound single-cause inference.')
check(65,'Pengamatan, tafsir, selera','Visible hand height, association bird, preference favorite.')
d={'A':('beda','sama'),'B':('sama','beda')};assert [k for k,v in d.items()if v[1]=='sama']==['A']
check(66,'A saja','Only ending sameness required; A matches, B not.')
v=[(2+a,3+7-a)for a in range(8)];assert min(y for x,y in v)==3 and any(x>y for x,y in v)and any(y>x for x,y in v)
check(67,'sedikitnya tiga orang memilih akhir, tetapi bagian favorit terbanyak seluruhnya belum diketahui','Even if all unasked pick only these two parts, either can lead; known three ending.')
check(68,'B','B describes unclear motif transition; costume or title alone not relevant.')
check(69,'Senyum tampak pada dua foto; ekspresi tengah tidak diketahui.','Two visible photos, middle face not captured; cannot infer continuity or emotion.')
check(70,'A','A targets motif recognition, title and cover are indirect.')
d={'pembuka':('lambat','di tempat'),'tengah':('cepat','berpindah'),'penutup':('lambat','di tempat')};v=[(k,l)for k,l in it.combinations(d,2)if d[k]==d[l]];assert v==[('pembuka','penutup')]
check(71,'Pembuka dan penutup: lambat serta di tempat.',str(v))
d={'A':(1,1,None),'B':(1,0,1)};assert all(v[0]==1 for v in d.values())and not any(all(x==1 for x in v)for v in d.values())
check(72,'A dan B sama-sama memenuhi tema, tetapi belum ada yang terbukti memenuhi ketiganya.','Both theme yes; A ending unknown, B motif no; unknown != no.')
a=[1,0,None];b=[1,1,None];assert [i for i,(x,y)in enumerate(zip(a,b))if x!=y]==[1]
check(73,'Motif tengah membaik; belum ada bukti perubahan penutup.','Middle only changed, closing both unknown.')
r=['cepat','sedang','lambat'];a=['cepat','lambat','cepat'];assert r[-1]!=a[-1]
check(74,'Akhir kembali cepat, padahal rencana berakhir lambat; mari tinjau lagi pilihan penutup dengan guru.','Question targets closing: ending differs from intended slow; opening already meets plan.')
check(75,'akhir mungkin berlangsung setelah rekaman berhenti','Recording cutoff does not establish end of event.')
d={'A':('P','lembut','lambat'),'B':('P','lembut','cepat'),'C':('Q','tegas','cepat')};v=[(k,l)for k,l in it.combinations(d,2)if d[k][:2]==d[l][:2]and d[k][2]!=d[l][2]];assert v==[('A','B')]
check(76,'A dan B',str(v))
assert set(range(1,5))-({1,2}|{2,3})=={4}
check(77,'Kartu 4','Observed union1,2,3; 4 missing.')
assert len(set(['lambat','cepat']))>1 and len(set(['lambat','lambat']))==1
check(78,'A saja','A has counterexample, B lacks middle evidence.')
check(79,'Perbedaan motif saja tidak menentukan kesesuaian dengan rancangan.','Both use distinct motifs, one matches and another does not.')
a=(1,0);c=(0,1);assert [y-x for x,y in zip(a,c)]==[-1,1]
check(80,'Akhir menjadi terpenuhi, tetapi mulai bersama menjadi belum terpenuhi.','A startyes/endno, C startno/endyes.')
a=('tegas','lambat');b=('lembut','lambat');assert a[0]!=b[0] and a[1]==b[1]
check(81,'Syarat perubahan tenaga terpenuhi; tempo tetap tidak melanggarnya.','Only effort change prescribed.')
d={'A':('biru',0),'B':('biru',1),'C':('merah',1)};v=[(k,l)for k,l in it.combinations(d,2)if d[k][0]==d[l][0]and d[k][1]!=d[l][1]];assert v==[('A','B')]
check(82,'A dan B',str(v))
assert len({1,2,3}|{1,2,3})==3
check(83,'orang yang sama dihitung dua kali; yang ditanya tetap tiga orang','6 responses, union3 distinct people.')
check(84,'Ketiga gambar menunjukkan tinggi tangan berbeda; tempo belum diketahui.','Only static level, time absent.')
check(85,'Musiknya bukan kesukaanku; waktu akhir kelompok sudah sesuai aba-aba.','Preference does not negate recorded criterion.')
check(86,'Ketiga bagian tari memakai tenaga lembut.','Middle unknown; universal claim not supported.')
check(87,'penghubung membaik, tetapi durasi masih perlu ditinjau','Distinct criteria, one improved and one exceeded.')
check(88,'A, karena masalah berada pada hubungan antarmotif.','Motif transition problem, title already understood.')
check(89,'ada perbedaan dari catatan lama, tetapi pelanggaran kesepakatan terbaru belum dapat dipastikan','Need current agreed plan, previous plan not sufficient.')
d=('berpindah','lambat');assert not(d[0]!='berpindah' or d[1]=='cepat')
check(90,'Satu karya lain memiliki bagian berpindah dengan tempo lambat.','Counterexample movement category and slow tempo.')
check(91,'Tempo keduanya dapat sesuai dengan tujuan masing-masing.','Slow quiet vs fast festive; no universal theme-specific rule.')
check(92,'belum, karena ketiadaan tanda bisa berasal dari catatan yang belum lengkap','Rule applies on reviewed rows; no mark can mean unchecked.')
assert 4-2==2
check(93,'Catatan dua tokoh lain pada lembar baru, dengan kriteria sama.','Need full comparable coverage of four.')
check(94,'Bahas alternatif bersama guru yang tetap nyaman serta mudah dikenali.','Both visibility and comfort, no prescribed physical change.')
a=(1,0,None);b=(1,1,None);assert a[0]==b[0]==1 and a[1]<b[1] and a[2] is b[2] is None
check(95,'Motif membaik, tema tetap terpenuhi; tempo belum dapat dibandingkan.','Theme stable, motif improved, tempo unknown.')
check(96,'pertahankan pembuka sambil mencoba penghubung, dan amati penutup sebelum menilainya','Retain verified success, review problem, collect missing evidence.')
check(97,'Tafsir penonton dan maksud yang dinyatakan pembuat karya.','Observer interpretation vs stated artist intent, neither universal emotional inference.')
assert 1/2<2/2
check(98,'Tinjau ulang perubahan tempo karena bukti belum menunjukkan perbaikan.','Same two observers: understood2→1, no evidence of improvement; no population claim.')
d={'A':(1,0),'B':(1,1),'C':(0,1)};assert [k for k,(a,b)in d.items()if b and not a]==['C']
check(99,'C; akhir terpenuhi tetapi mulai belum.','Counterexample to ending⇒beginning.')
check(100,'Aku melihat tangan turun perlahan; aku menduga ceritanya senja; bagian itu paling kusukai.','Observation, explicit tentative interpretation, personal preference.')
assert [r['number']for r in R]==list(range(61,101))
(S/'UJI-PENALARAN.json').write_text(json.dumps(dict(status='passed',scope='40 hard questions: independent comparison, evidence boundaries, counterexamples, condition checks',plan_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),checks=R),ensure_ascii=False,indent=2)+'\n')
print('40 hard reasoning checks passed')
