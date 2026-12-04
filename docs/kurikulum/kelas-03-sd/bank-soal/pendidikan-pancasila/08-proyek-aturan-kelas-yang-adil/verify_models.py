"""Pemeriksaan terbatas isi 26 butir; bukan pembuktian mutu semantik 100 soal."""
from itertools import combinations
import json
checks=[]
def ck(n,condition,note):
    assert condition,(n,note)
    checks.append({'question':n,'scope':note,'passed':True})
# 61: waktu dan kelengkapan merupakan dua syarat terpisah.
cases=[(8*60+55,True),(8*60+50,False),(9*60+5,True)]
ck(61,[(t<540,t<540 and complete) for t,complete in cases]==[(True,True),(True,False),(False,False)],'Tabel tiga kasus: P hanya waktu; Q waktu DAN jumlah sama.')
ck(63,3*2==6 and 6>4 and 3<4,'Samakan 10 menjadi20 kesempatan; pola A6, B4; angka mentah A3<B4.')
ck(65,({'A','B','C','E'}-{'A','B'})=={'C','E'},'Peminat aktif dikurangi yang sudah mencoba; D telah memilih tidak ikut.')
ck(66,595+20==605+10==615 and 616>615,'09.55+20 dan10.05+10 keduanya10.15; pengamatan10.16.')
cards={'P':{'alat','waktu'},'Q':{'waktu','keadaan'},'R':{'alat','keadaan'}}
ck(67,all(cards[a]|cards[b]=={'alat','waktu','keadaan'} for a,b in combinations(cards,2)) and cards['P']|cards['P']!={'alat','waktu','keadaan'},'Semua pasangan kartu berbeda mencakup3isi; duaP tidak.')
ck(68,(4-1,2-1,4-2,1-1)==(3,1,2,0),'Selisih tanda tanpa/dengan pengingat3/1; pengingat lama/baru2/0.')
p_end=3;r_end=p_end+1;q_end=4+2;s_end=max(r_end,q_end)+2
ck(69,(p_end,r_end,q_end,s_end)==(3,4,6,8),'Ketergantungan P→R; Q baru tersedia4; S menungguR/Q.')
ck(73,10+7-3==14 and 18-14==4 and 8!=10,'Gabungan tanggapan14; empat belum menanggapi; delapan tindakan diamati terpisah dari sepuluh pernyataan paham.')
packs={'P':{'tindakan','tempat'},'Q':{'tempat','waktu'},'R':{'tindakan'},'S':{'waktu'}}
feasible=[pair for pair in combinations(packs,2) if all(sum(x in packs[z] for z in pair)>=2 for x in ['tindakan','tempat','waktu'])]
ck(74,not feasible,'Enumerasi6pasangan: tidak ada setiap aspek diperiksa dua paket.')
ck(75,{'K','L'}|{'M','N'}=={'K','L','M','N'} and {'K','M'}|{'L','N'}=={'K','L','M','N'},'Gabungan tempat serta gabungan waktu masing-masing mencakupempat kasus.')
a={('K',550),('L',555),('M',560)};b={('L',555),('M',560),('N',560)}
ck(76,len(a|b)==4 and sum(t==560 for _,t in a|b)==2,'Dua catatan ganda; empat kejadian unik, dua pada09.20.')
ck(78,len('ABCDEFAB')==len('AABBCCDD')==8 and len(set('ABCDEFAB'))==6 and len(set('AABBCCDD'))==4 and 0<2,'Giliran sama8, orang berbeda6→4; E/F belum mendapat giliran meski pemotongan2→0.')
reviews={'A':set('BC'),'B':set('AD'),'C':set('AB'),'D':set('CD')}
incoming=lambda data,who:{x for x,targets in data.items() if x!=who and who in targets}
short=[who for who in reviews if len(incoming(reviews,who))<2]
fixed={k:set(v) for k,v in reviews.items()};fixed['D'].remove('D');fixed['A'].add('D')
ck(79,short==['D'] and all(len(incoming(fixed,k))>=2 for k in fixed),'Tiga rancangan sudah ditelaah dua kelompok; D baruB; satu tambahanA→D mencukupi, pengulanganB→D tidak.')
packages={'P':(3,{'contoh','lisan'}),'Q':(2,{'tulisan','hasil'}),'R':(2,{'contoh','hasil'}),'S':(4,{'lisan','tulisan'})}
valid=[pair for pair in combinations(packages,2) if sum(packages[x][0] for x in pair)<=5 and set.union(*(packages[x][1] for x in pair))=={'contoh','lisan','tulisan','hasil'}]
ck(80,valid==[('P','Q')],'Enumerasi6pasangan; hanyaP+Qberbiaya≤5danmencakup4kebutuhan.')
books={'X':(True,False),'Y':(False,True),'Z':(True,True)}
ck(81,{k:('A' if old else 'B','A' if new else 'B') for k,(old,new) in books.items()}=={'X':('A','B'),'Y':('B','A'),'Z':('A','A')},'Pemetaan sebelum/ulang menurut dua atribut; X/Y pindah berlawanan, Ztetap.')
trials=list('ABC')+list('CDE');written=set('ABCD')
ck(83,(len(trials),len(set(trials)),len(written))==(6,5,4),'Percobaan enam, kasus berbeda lima, hasil tertulis empat.')
ck(86,{k:(t1<=602,t2<=602) for k,(t1,t2) in {'K':(600,605),'L':(603,604)}.items()}=={'K':(True,False),'L':(False,False)},'Pada10.02Kbaru masuk; Lbelummasuk/periksa.')
test={'A':{'tempat','waktu'},'B':{'waktu','pengganti'},'C':{'tempat'},'D':{'pengganti'}}
choices=[('A','C'),('A','B'),('A','D'),('B','C')]
ck(87,[pair for pair in choices if test[pair[0]]|test[pair[1]]!={'tempat','waktu','pengganti'}]==[('A','C')],'Dariempat opsi hanyaA+C tidakmencakuppengganti.')
ck(88,max(4,3)+2==6,'Dua mejaparalel; Rmemerlukan keduanya sesudahP/Q, selesai6.')
ck(89,15+2+1==18 and 15<18,'18dapat menunjukkan tindakan; statuspersetujuan15/2/1tetapterpisah.')
ck(90,({'masuk'}&{'masuk','periksa'})=={'masuk'},'Irisanfakta yangdiwajibkan tandaversi1/2hanya masuk; periksadijaminversi2saja.')
data={'P':(6,8),'Q':(5,4),'R':(6-1,6),'S':(6,7)}
ck(91,min((v[1],k) for k,v in data.items() if v[0]==6)==(7,'S'),'SesudahdeduplikasiR5; pilihminwaktudiantarayangmelayani6.')
ck(93,(4-1,12-1,3,12)==(3,11,3,12),'Satu baris salahganda dihapus daripembilang dan penyebutlama; barutetap.')
functions=[lambda t,c:t,lambda t,c:c,lambda t,c:t and c,lambda t,c:t or c]
trial_pairs=[[(True,False),(False,True)],[(True,True),(False,False)],[(True,False),(True,True)],[(False,True),(False,False)]]
distinct=[len({tuple(f(t,c) for t,c in pair) for f in functions}) for pair in trial_pairs]
ck(95,distinct==[4,1,2,2],'Empat aturan mempunyai pola berbeda hanya pada pasangan silang; opsi lain membedakan1/2kelompok saja.')
ck(96,len((set('ABCD')|set('CDE'))-{'B'})==4,'Gabungkanduasumberlalu keluarkanrencanaB; A/C/D/Esah.')
ck(99,18-1+1==18 and 18+1==19,'18pasti sesudahkoreksi+temuan;1belum diketahui memberi maksimum19.')
print(json.dumps({'bounded_model_checks':checks,'questions':len(checks),'passed':len(checks),'limitation':'Model hanya memeriksa aspek yang tercantum; tidak membuktikan seluruh opsi/pembahasan, naturalitas, kesesuaian fase, ataupun tingkat sulit.'},ensure_ascii=False,indent=2))
