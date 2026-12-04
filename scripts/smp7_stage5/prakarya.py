"""32 curriculum-aligned classroom case packets; 20 task designs × 5 project cases each.
Questions sharing a task design are explicit case variants, never claimed as independent designs.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations,permutations
import json,hashlib,math
from core import HERE,ROOT,SUBJECTS,save
from profiles import PROFILES
BANK={s:{n:[]for n in range(1,9)}for s in PROFILES}
def add(s,n,v,design,level,prompt,ans,wrong,why,certificate=None):
 ans=str(ans);wrong=list(dict.fromkeys(str(w)for w in wrong if str(w)!=ans));assert len(wrong)>=3,(s,n,v,design,ans,wrong)
 src={'kind':'baru','subject':s,'grade':'smp_7','material':n,'design':design,'variant':v+1,'case':v+1,'authoring_file':'scripts/smp7_stage5/prakarya.py','authoring_file_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'profile_file':'scripts/smp7_stage5/profiles.py','profile_file_sha256':hashlib.sha256((HERE/'profiles.py').read_bytes()).hexdigest()}
 BANK[s][n].append({'difficulty':{'e':'mudah','m':'sedang','h':'sulit'}[level],'prompt':prompt,'answer':ans,'wrong':wrong[:3],'explanation':why,'source':src,'certificate':certificate})
def number(s,n,v,design,prompt,value,why,cert,unit=''):
 value=Fraction(value);fmt=lambda x:(''if not unit else'')+str(x)+(' '+unit if unit else'')
 wrong=[value+d for d in [1,-1,2,-2,3,4]if value<0 or value+d>=0]
 add(s,n,v,design,'h',prompt,fmt(value),[fmt(w)for w in wrong],why,cert)
def run():
 for s,profiles in PROFILES.items():
  for n in range(1,9):
   for v,profile in enumerate(profiles):
    project,material,strength,limitation,procedure,test,defect,improvement=profile
    need={'prakarya-budi-daya':'kegiatan budi daya yang terawat dan dapat dipantau','prakarya-kerajinan':'produk kerajinan yang sesuai fungsi dan nyaman digunakan','prakarya-pengolahan':'hasil pengolahan yang sesuai kebutuhan dan prosedur keamanan pangan','prakarya-rekayasa':'alat atau model yang membantu menyelesaikan masalah teknis'}[s]
    d=dict(zip(['project','material','strength','limitation','procedure','test','defect','improvement'],profile));d['need']=need
    phase={1:f'Dalam pengenalan bahan untuk {project}, kelas mengamati {material}. Catatan awal: {strength}; {limitation}.',2:f'Kelompok menelaah peluang {project} untuk memenuhi {need}. Sumbernya {material}. Temuan awal: {strength}; {limitation}.',3:f'Pada eksplorasi teknik {project}, prosedur yang ditetapkan ialah {procedure}. Pemeriksaan dilakukan dengan {test}. Temuan uji awal: {defect}.',4:f'Desain {project} memakai {material} untuk memenuhi {need}. Catatan awal: {limitation}; model awal menunjukkan {defect}. Kriteria uji: {test}.',5:f'Kelompok menyiapkan {project}. Bahan: {material}. Catatan yang harus ditindaklanjuti: {limitation}. Prosedur yang disiapkan: {procedure}.',6:f'Pembuatan {project} mengikuti prosedur {procedure}. Catatan proses menunjukkan {defect}. Perbaikan yang hendak dicoba: {improvement}. Pemeriksaan: {test}.',7:f'Kelompok menilai hasil {project} melalui {test}. Uji awal menemukan {defect}; usulan revisinya {improvement}.',8:f'Portofolio {project} menyimpan catatan {material}, prosedur {procedure}, dan temuan {defect}. Kelompok mengusulkan {improvement} untuk dibahas dalam presentasi.'}[n]
    # Include needed profile evidence without inventing technical specifications.
    context=phase+'\nCatatan pengenalan: '+strength+'; '+limitation+'.'
    for i,line in enumerate((HERE/f'prakarya-{n:02}.txt').read_text().splitlines(),1):
     if not line:continue
     fields=line.split('|');assert len(fields)==7
     lev,p,a,w1,w2,w3,why=fields
     add(s,n,v,f'fase{n}-teks{i}',lev,context+'\n\n'+p.format(**d),a.format(**d),[w.format(**d)for w in [w1,w2,w3]],why.format(**d))
     BANK[s][n][-1]['source'].update(task_file=f'scripts/smp7_stage5/prakarya-{n:02}.txt',task_file_sha256=hashlib.sha256((HERE/f'prakarya-{n:02}.txt').read_bytes()).hexdigest(),task_line=i)
    for i,line in enumerate((HERE/'prakarya-hard.txt').read_text().splitlines(),1):
     k,p,a,w1,w2,w3,why=line.split('|')
     if int(k)!=n:continue
     add(s,n,v,f'fase{n}-kritik{i}','h',context+'\n\n'+p.format(**d),a.format(**d),[w.format(**d)for w in [w1,w2,w3]],why.format(**d))
     BANK[s][n][-1]['source'].update(task_file='scripts/smp7_stage5/prakarya-hard.txt',task_file_sha256=hashlib.sha256((HERE/'prakarya-hard.txt').read_bytes()).hexdigest(),task_line=i)
    numeric(s,n,v,context,project)
 for s,ns in BANK.items():
  for n,a in ns.items():
   from collections import Counter
   assert len(a)==100 and Counter(q['difficulty']for q in a)=={'mudah':30,'sedang':30,'sulit':40},(s,n,len(a))
 return BANK

def numeric(s,n,v,context,project):
 k=v+2;prefix=f'Untuk {project}, '
 if n==1:
  N=20+v*2;A=12+v;B=13+v;lower=A+B-N;upper=min(A,B)
  number(s,n,v,'sifat-irisan-batas',context+f'\n\nDari {N} sampel, {A} memiliki ciri X dan {B} memiliki ciri Y. Tidak ada informasi irisan lain. Berapa sampel paling sedikit yang pasti memiliki kedua ciri?',lower,f'Gabungan tidak melebihi {N}. Irisan sekurang-kurangnya {A}+{B}−{N}={lower}; batas itu mungkin dicapai.',{'kind':'intersection_min','N':N,'A':A,'B':B,'value':lower})
  rows=[(i,i%k==0,i%3==0)for i in range(1,25+v)]
  wins=[i for i,x,y in rows if x and not y]
  number(s,n,v,'pemilahan-dua-kriteria',context+f'\n\nSampel bernomor 1–{24+v} disaring menurut kartu identifikasi latihan: nomor kelipatan {k} mempunyai ciri X; kelipatan 3 mempunyai ciri Y. Kelompok sasaran memerlukan X tetapi bukan Y. Ada berapa sampel sasaran? Aturan nomor hanya kode latihan.',len(wins),'Nomor yang memenuhi kedua syarat adalah '+(', '.join(map(str,wins))or'tidak ada')+'. Kelipatan bersama dikeluarkan.',{'kind':'filter','limit':24+v,'a':k,'b':3,'value':len(wins)})
  sets=[{'X','Y'},{'Y','Z'},{'Z','W'},{'X','W'}];cost=[3,4,3,k+2];budget=6
  good=[c for size in range(1,5)for c in combinations(range(4),size)if set.union(*(sets[i]for i in c))=={'X','Y','Z','W'} and sum(cost[i]for i in c)<=budget]
  number(s,n,v,'cakupan-pemeriksaan',context+f'\n\nEmpat pemeriksaan bahan mencakup ciri: P=X,Y; Q=Y,Z; R=Z,W; S=X,W. Biayanya berturut-turut 3,4,3,{k+2} token. Semua X,Y,Z,W harus diperiksa dengan biaya paling banyak 6 token. Berapa paling sedikit pemeriksaan yang perlu dipilih?',min(map(len,good)),f'P dan R mencakup empat ciri dengan biaya 6; satu pemeriksaan hanya mencakup dua ciri. Jadi minimum dua pemeriksaan.',{'kind':'cover','sets':[list(x)for x in sets],'costs':cost,'budget':budget,'value':min(map(len,good))})
  pos=k+3;total=2*pos+3;correct=total-2
  number(s,n,v,'identifikasi-kesalahan-kartu',context+f'\n\nKartu identifikasi menyebut tepat {pos} dari {total} sampel mempunyai X. Dua kartu tertukar: satu sampel X diberi tanda bukan-X dan satu bukan-X diberi tanda X. Jumlah tanda X tampak tetap benar. Berapa kartu yang identitas X-nya benar?',correct,f'Pertukaran dua kartu menjaga total tanda X, tetapi dua identitas tetap salah. Kartu benar {total}−2={correct}.',{'kind':'swap','total':total,'errors':2,'value':correct})
 elif n==2:
  # Integer resource planning, with residual constraints rather than proportional extrapolation.
  supplies=(17+v*3,22+v*2);req=(3,4);best=min(supplies[0]//3,supplies[1]//4)
  number(s,n,v,'kapasitas-peluang',prefix+f'persediaan untuk paket demonstrasi adalah {supplies[0]} bagian bahan utama dan {supplies[1]} bagian pelengkap. Satu paket memerlukan 3 utama dan 4 pelengkap. Bahan tidak dapat dibagi antarwaktu. Berapa paket lengkap paling banyak yang layak dijanjikan?',best,'Batas bahan utama '+str(supplies[0]//3)+' paket; batas pelengkap '+str(supplies[1]//4)+'. Ambil batas yang lebih kecil, bukan jumlah kedua batas.',{'kind':'capacity','stocks':supplies,'requirements':req,'value':best})
  aa=6+v;bb=10+v;cc=4+v;dd=8+v
  answer='kelompok A'if Fraction(aa,bb)>Fraction(cc,dd)else'kelompok B'
  add(s,n,v,'proporsi-kebutuhan','h',prefix+f'kelompok A melaporkan kebutuhan pada {aa} dari {bb} responden, kelompok B pada {cc} dari {dd}. Dengan menilai proporsi dalam sampel, kelompok mana lebih tinggi?',answer,['keduanya sama','tidak dapat dibandingkan meskipun penyebut ada','kelompok B'if answer=='kelompok A'else'kelompok A'],f'Bandingkan {aa}/{bb} dan {cc}/{dd} melalui perkalian silang. Ini perbandingan sampel, bukan bukti seluruh penduduk.',{'kind':'fraction_compare','a':[aa,bb],'b':[cc,dd],'value':answer})
  prices=[(3,7+v),(5,11+v),(8,17+v)];budget=29+v
  vals=[(3*a+5*b+8*c,a,b,c)for a in range(8)for b in range(8)for c in range(8)if (7+v)*a+(11+v)*b+(17+v)*c<=budget];best=max(x[0]for x in vals)
  number(s,n,v,'paket-sumber-daya',prefix+f'bahan pendukung tersedia dalam paket 3 unit seharga {7+v} token, 5 unit seharga {11+v}, atau 8 unit seharga {17+v}. Paket boleh dipadukan dan dibeli lebih dari satu. Dengan {budget} token, berapa unit terbanyak yang bisa disediakan?',best,'Enumerasi kombinasi paket yang tidak melampaui anggaran menghasilkan maksimum '+str(best)+' unit. Harga per unit saja belum menjamin kombinasi terbaik.',{'kind':'knapsack','items':prices,'budget':budget,'value':best})
  both=3+v;onlyA=7+v;onlyB=5;N=onlyA+onlyB+both+4
  number(s,n,v,'kebutuhan-tanpa-ganda',prefix+f'dalam survei {N} orang, {onlyA+both} memerlukan fungsi A, {onlyB+both} fungsi B, dan {both} memerlukan keduanya. Berapa responden tidak melaporkan A maupun B?',4,f'Pemerlukan sedikitnya satu fungsi = {onlyA+both}+{onlyB+both}−{both}={N-4}. Sisanya {N}−{N-4}=4.',{'kind':'union_complement','N':N,'A':onlyA+both,'B':onlyB+both,'both':both,'value':4})
 elif n==3:
  # Inspecting comparability, not prescribing physical loads or doses.
  samples=[('P','lama','kecil'),('Q','baru','kecil'),('R','baru','besar'),('S','lama','besar')]
  pairs=[('P','Q'),('P','R'),('P','S'),('Q','S')]
  add(s,n,v,'uji-teknik-adil','h',prefix+f'catatan percobaan mencantumkan P: teknik lama, ukuran kecil; Q: teknik baru, ukuran kecil; R: teknik baru, ukuran besar; S: teknik lama, ukuran besar. Kondisi lain setara. Pasangan mana menguji perubahan teknik pada ukuran tetap?', 'P dan Q',['P dan R','P dan S','Q dan S'],'P dan Q berbeda pada teknik saja. P–R dan Q–S mengubah dua faktor; P–S hanya mengubah ukuran.',{'kind':'fixed_pair','value':'P dan Q'})
  jobs=[k,3,k+1];total=jobs[0]+max(jobs[1],jobs[2]);number(s,n,v,'langkah-paralel',prefix+f'satu eksplorasi mempunyai persiapan {k} menit. Setelahnya, pemeriksaan bahan 3 menit dan pengamatan teknik {k+1} menit dilakukan petugas berbeda secara paralel. Tanpa waktu pindah tambahan, berapa menit minimum sampai keduanya selesai?',total,f'Persiapan harus selesai dahulu, lalu dua cabang berjalan bersama. Waktu {k}+maks(3,{k+1})={total} menit.',{'kind':'parallel','pre':k,'branches':[3,k+1],'value':total},'menit')
  bad=2+v;total=12+v;remaining=total-bad;times=remaining*2
  number(s,n,v,'ulangan-layak',prefix+f'ada {total} sampel teknik; {bad} tidak memenuhi syarat bahan sebelum uji. Setiap sampel layak diperiksa dua kali, sementara yang tidak layak tidak dipakai. Berapa pemeriksaan sampel layak dijadwalkan?',times,f'Sampel layak {total}−{bad}={remaining}; masing-masing dua pemeriksaan sehingga {times}. Ini jadwal pemeriksaan, bukan jaminan hasilnya sama.',{'kind':'multiply_remainder','total':total,'excluded':bad,'times':2,'value':times})
  costs=[4+v,5+v,7+v];covers=[{'teknik','bahan'},{'bahan','alat'},{'teknik','alat'}];best=min(sum(costs[i]for i in c)for l in range(1,4)for c in combinations(range(3),l)if set.union(*(covers[i]for i in c))=={'teknik','bahan','alat'})
  number(s,n,v,'rencana-eksplorasi-termurah',prefix+f'paket pemeriksaan P mencakup teknik dan bahan dengan biaya {costs[0]} token; Q bahan dan alat seharga {costs[1]}; R teknik dan alat seharga {costs[2]}. Semua tiga aspek harus tercakup. Berapa biaya minimum?',best,f'Satu paket tidak cukup. Bandingkan tiga pasangan paket; pasangan P–Q memberi biaya terkecil {best} token.',{'kind':'cover_cost','sets':[list(x)for x in covers],'costs':costs,'value':best})
 elif n==4:
  W=13+v;strip=3;gap=1;maxn=(W+gap)//(strip+gap)
  number(s,n,v,'tata-letak-rancangan',prefix+f'panel rancangan lebarnya {W} satuan. Setiap bagian contoh memerlukan lebar 3 dan sela antarbagiannya 1; tidak ada tepi wajib. Berapa bagian paling banyak yang muat berjajar?',maxn,f'Untuk x bagian, kebutuhan 3x+(x−1)={strip+gap}x−1. Syarat tidak melebihi {W} memberi maksimum {maxn}.',{'kind':'layout','width':W,'part':3,'gap':1,'value':maxn})
  nitems=7+v;parts=3;spare=2;cap=5;packs=math.ceil((nitems*parts+spare)/cap)
  number(s,n,v,'bahan-dan-cadangan',prefix+f'rencana memerlukan {nitems} unit model, masing-masing 3 bagian bahan, ditambah 2 bagian cadangan untuk seluruh kelompok. Bahan dijual per paket 5 bagian. Berapa paket minimum?',packs,f'Kebutuhan {nitems}×3+2={nitems*3+2}; pembelian dibulatkan ke atas per lima, menjadi {packs} paket.',{'kind':'ceil_purchase','count':nitems,'per':3,'spare':2,'pack':5,'value':packs})
  conditions=[('A',3,7),('B',4,6),('C',5,5),('D',6,4)];limit=3+v%3;maxcost=7+v;wins=[name for name,cost,width in conditions if cost<=maxcost and width>=limit+2]
  number(s,n,v,'desain-irisan-syarat',prefix+f'empat rancangan mempunyai pasangan biaya/lebar ruang fungsi: A=3/7, B=4/6, C=5/5, D=6/4. Satuan biaya token dan lebar satuan model. Batas biaya {maxcost}; lebar sekurang-kurangnya {limit+2}. Ada berapa rancangan memenuhi kedua syarat?',len(wins),'Periksa kedua syarat untuk setiap rancangan. Yang memenuhi: '+', '.join(wins)+'. Memenuhi satu syarat saja belum cukup.',{'kind':'design_filter','records':conditions,'cost_limit':maxcost,'min_width':limit+2,'value':len(wins)})
  a=2+v;b=3;target=2*a+3*(2+v%2);opts=[(x,y)for x in range(10)for y in range(10)if a*x+b*y==target];least=min(x+y for x,y in opts)
  number(s,n,v,'rancangan-modul-minimum',prefix+f'panjang model harus tepat {target} satuan. Modul P panjang {a}, Q panjang 3. Modul boleh diulang dan tidak dipotong atau ditumpuk. Berapa jumlah modul paling sedikit?',least,'Daftar pasangan banyak P dan Q yang tepat panjangnya: '+', '.join(f'({x},{y})'for x,y in opts)+f'. Nilai terkecil jumlah modul ialah {least}.',{'kind':'exact_modules','lengths':[a,b],'target':target,'value':least})
 elif n==5:
  total=25+v*3;bad=3+v;per=4;best=(total-bad)//per
  number(s,n,v,'bahan-layak-per-kelompok',prefix+f'ada {total} bagian bahan. Sebanyak {bad} ditahan untuk pemeriksaan dan tidak boleh dipakai. Setiap kelompok memerlukan 4 bagian layak. Berapa kelompok paling banyak dapat mulai dengan bahan itu?',best,f'Bahan siap pakai {total}−{bad}={total-bad}; pembagian bulat per empat memberi {best} kelompok.',{'kind':'capacity','stocks':[total-bad],'requirements':[4],'value':best})
  setup=k;work=3;groups=5+v;tools=2;time=setup+math.ceil(groups/tools)*work
  number(s,n,v,'alat-bersama-jadwal',prefix+f'dua alat setara diperiksa bersama selama {setup} menit. Setelah itu {groups} kelompok masing-masing memerlukan satu alat selama 3 menit; alat dipakai satu kelompok pada satu waktu, tanpa waktu pindah. Berapa menit paling cepat semuanya selesai?',time,f'Sesudah pemeriksaan, ada pembagian {math.ceil(groups/2)} gelombang pemakaian. Total {setup}+{math.ceil(groups/2)}×3={time} menit.',{'kind':'tool_waves','setup':setup,'groups':groups,'tools':2,'duration':3,'value':time},'menit')
  qty=19+v*2;cap=6;boxes=math.ceil(qty/cap)
  number(s,n,v,'wadah-pemisahan',prefix+f'{qty} sampel layak dan 5 sampel belum layak harus disimpan terpisah status. Satu wadah memuat paling banyak 6 sampel dan tidak boleh mencampur status. Berapa wadah paling sedikit?',boxes+1,f'Sampel layak membutuhkan pembulatan atas {qty}/6={boxes} wadah; lima yang belum layak membutuhkan satu wadah tersendiri.',{'kind':'separate_bins','quantities':[qty,5],'capacity':6,'value':boxes+1})
  N=14+v;A=5+v;B=6;inter=2
  number(s,n,v,'dua-alasan-ditahan',prefix+f'dari {N} bagian bahan, {A} belum jelas asalnya dan 6 belum selesai diperiksa kondisinya; 2 termasuk keduanya. Bagian dengan salah satu masalah ditahan. Berapa yang siap dipakai menurut dua pemeriksaan ini?',N-A-B+inter,f'Bahan ditahan {A}+6−2={A+4}. Kurangi dari {N}; jangan menghitung dua kali bagian dengan dua masalah.',{'kind':'union_complement','N':N,'A':A,'B':B,'both':inter,'value':N-A-B+inter})
 elif n==6:
  a=k;b=k+1;c=3;end=a+max(b,c)+2
  number(s,n,v,'jalur-proses-terpanjang',prefix+f'P berlangsung {a} menit. Q {b} menit dan R 3 menit sama-sama baru mulai setelah P; petugas serta alatnya terpisah. S membutuhkan 2 menit dan menunggu Q serta R. Tanpa jeda lain, kapan semua tahap selesai sejak awal?',end,f'Jalur terlama ialah P lalu cabang terlama lalu S: {a}+maks({b},3)+2={end} menit.',{'kind':'dag_time','durations':{'P':a,'Q':b,'R':c,'S':2},'edges':[['P','Q'],['P','R'],['Q','S'],['R','S']],'value':end},'menit')
  cycles=3+v;sample=4;missing=2;rec=cycles*sample-missing
  number(s,n,v,'data-hilang-jumlah',prefix+f'{sample} objek diamati pada {cycles} waktu. Dua catatan pengamatan tidak tersedia dan tidak boleh diisi tebakan. Berapa catatan hasil yang benar-benar tersedia?',rec,f'Catatan yang direncanakan {sample}×{cycles}; kurangi dua yang hilang, sehingga {rec}. Data hilang bukan hasil nol.',{'kind':'multiply_remainder','total':cycles*sample,'excluded':2,'times':1,'value':rec})
  versions=[2,3+v,4];amounts=[5,7,8];total=sum(x*y for x,y in zip(versions,amounts));mean=Fraction(total,sum(amounts))
  number(s,n,v,'rerata-proses-berbobot',prefix+f'waktu kerja per unit pada tiga kelompok ialah {versions[0]}, {versions[1]}, dan {versions[2]} menit; jumlah unitnya 5,7,8. Berapa rerata waktu per unit seluruh 20 unit?',mean,f'Total waktu unit {versions[0]}×5+{versions[1]}×7+{versions[2]}×8={total}. Bagi 20, bukan membagi jumlah tiga rerata dengan tiga.',{'kind':'weighted_mean','values':versions,'weights':amounts,'value':str(mean)},'menit')
  changes=[-2,3+v,-4,2];prefixes=[sum(changes[:i])for i in range(1,5)];need=max(0,-min([0]+prefixes))
  number(s,n,v,'stok-minimum-proses',prefix+f'catatan bahan pada empat tahap berubah berturut-turut −2,+{3+v},−4,+2 bagian. Berapa stok awal bulat paling sedikit agar stok tidak pernah negatif, termasuk sebelum tahap pertama?',need,'Perubahan kumulatif: '+', '.join(map(str,prefixes))+f'. Nilai terendahnya {min([0]+prefixes)}; stok awal {need} cukup menutupnya.',{'kind':'prefix_stock','changes':changes,'value':need})
 elif n==7:
  N=18+v;A=12+v;B=11;both=8;passboth=both
  number(s,n,v,'kelulusan-dua-kriteria',prefix+f'{N} sampel diuji pada dua kriteria P dan Q. Sebanyak {A} lulus P, 11 lulus Q, dan 8 lulus keduanya. Berapa sampel gagal pada keduanya?',N-A-B+both,f'Lulus sedikitnya satu kriteria {A}+11−8={A+3}. Gagal keduanya {N}−{A+3}={N-A-B+both}.',{'kind':'union_complement','N':N,'A':A,'B':B,'both':both,'value':N-A-B+both})
  aa=8+v;bb=10+v;cc=16+v;dd=21+v;answer='versi P'if Fraction(aa,bb)>Fraction(cc,dd)else'versi Q'
  add(s,n,v,'tingkat-lulus','h',prefix+f'pada kondisi uji setara, versi P lulus {aa} dari {bb} uji dan versi Q {cc} dari {dd}. Mana yang proporsi kelulusan sampelnya lebih tinggi?',answer,['keduanya sama','tidak bisa dibandingkan karena penyebut berbeda','versi Q'if answer=='versi P'else'versi P'],f'Bandingkan {aa}/{bb} dengan {cc}/{dd} melalui perkalian silang. Kesimpulan terbatas pada uji tersebut.',{'kind':'fraction_compare','a':[aa,bb],'b':[cc,dd],'labels':['versi P','versi Q'],'value':answer})
  data=[k,k+1,k+1,k+2,k+6];median=sorted(data)[2]
  number(s,n,v,'nilai-tengah-hasil-uji',prefix+'lima hasil ukur pada satuan model adalah '+', '.join(map(str,data))+'. Satu hasil tinggi perlu ditelaah, tetapi data mentah tetap disimpan. Berapa median kelima data tanpa menghapus nilai itu?',median,f'Setelah diurutkan, data ketiga adalah {median}. Median menggunakan posisi tengah, tidak menghapus data tinggi.',{'kind':'median','data':data,'value':median})
  threshold=5+v;obs=[(threshold-1,True),(threshold,True),(threshold+1,False),(threshold+2,True)];wins=[i+1 for i,(x,safe)in enumerate(obs)if x>=threshold and safe]
  number(s,n,v,'kelulusan-dan-batas-aman',prefix+f'aturan demonstrasi mensyaratkan skor fungsi sekurang-kurangnya {threshold} dan status pemeriksaan aman. Catatan A=({threshold-1},aman), B=({threshold},aman), C=({threshold+1},belum aman), D=({threshold+2},aman). Berapa contoh dapat dinyatakan lulus aturan itu?',len(wins),'B dan D memenuhi dua syarat. A kurang skor, C belum memenuhi syarat aman meskipun skornya tinggi.',{'kind':'score_safe','threshold':threshold,'records':obs,'value':len(wins)})
 elif n==8:
  tasks=[(2+k,{'fungsi','ketertelusuran'}),(3+k,{'tampilan','ketertelusuran'}),(4+k,{'fungsi','tampilan'})];costs=[x[0]for x in tasks];sets=[x[1]for x in tasks];best=min(sum(costs[i]for i in c)for l in range(1,4)for c in combinations(range(3),l)if set.union(*(sets[i]for i in c))=={'fungsi','ketertelusuran','tampilan'})
  number(s,n,v,'prioritas-revisi-cakupan',prefix+f'tiga paket revisi aman telah disetujui: P menangani fungsi dan ketertelusuran seharga {costs[0]} token; Q tampilan dan ketertelusuran seharga {costs[1]}; R fungsi dan tampilan seharga {costs[2]}. Semua tiga sasaran harus tertangani. Berapa biaya minimum?',best,f'Satu paket belum cukup; bandingkan semua pasangan. P–Q paling murah, biayanya {best} token.',{'kind':'cover_cost','sets':[list(x)for x in sets],'costs':costs,'value':best})
  before=3+v;after=before+2;npre=10;npost=20
  number(s,n,v,'perubahan-proporsi-cacat',prefix+f'sebelum revisi ada {before} cacat dari 10 sampel; setelah revisi {after} cacat dari 20 sampel pada kondisi sebanding. Berapa penurunan proporsi cacat dalam poin persentase?',before*10-after*5,f'Proporsi awal {before*10}%; sesudah {after*5}%. Selisih {before*10-after*5} poin persentase, bukan selisih jumlah cacat mentah.',{'kind':'percentage_difference','a':[before,10],'b':[after,20],'value':before*10-after*5})
  duration=18+v;talk=4;demo=5;question=3;reserve=duration-talk-demo-question
  number(s,n,v,'presentasi-anggaran-waktu',prefix+f'presentasi mendapat {duration} menit. Penjelasan 4 menit, demonstrasi 5, dan tanya-jawab 3 harus tetap utuh. Waktu sisanya dibagi rata untuk dua pembahasan revisi. Berapa menit tiap pembahasan?',Fraction(reserve,2),f'Waktu yang belum dialokasikan {duration}−4−5−3={reserve}; bagi dua sehingga {Fraction(reserve,2)} menit.',{'kind':'time_partition','total':duration,'fixed':[4,5,3],'parts':2,'value':str(Fraction(reserve,2))},'menit')
  people=12+v;P=8;Q=7;overlap=5
  number(s,n,v,'umpan-balik-orang-unik',prefix+f'{people} pengguna memberi umpan balik; 8 meminta perbaikan P, 7 meminta Q, dan 5 meminta keduanya. Berapa pengguna yang meminta sedikitnya satu dari P atau Q?',P+Q-overlap,f'Jumlah orang unik 8+7−5=10. Peminta kedua revisi dihitung sekali.',{'kind':'union','A':P,'B':Q,'both':overlap,'value':10})
if __name__=='__main__':save(HERE/'PRAKARYA-AUTHORING.json',run());print('Prakarya: 32 materials, 3200 authored items')
