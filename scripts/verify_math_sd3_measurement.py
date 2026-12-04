import pathlib,csv,itertools,json,re
p=(pathlib.Path(__file__).resolve().parents[1]/'docs/kurikulum/kelas-03-sd/bank-soal/matematika/06-pengukuran-panjang-massa-dan-waktu/impor.csv');rows=list(csv.DictReader(p.open(encoding='utf-8-sig')));models={}
def ck(n,answer):
 actual=rows[n-1][rows[n-1]['kunci'].lower()];assert actual==re.sub(r'([,;:])(?=\S)', r'\1 ',str(answer)),(n,actual,answer);models[n]=actual
def hm(minutes):return f'{minutes//60:02d}.{minutes%60:02d}'
n=next(n for n in range(1,10) if n*80-(n-1)*10>=250);ck(61,f'{n} tali dan {n*80-(n-1)*10-250} cm')
ck(62,3*(19-7)+2*(19-7+5))
v=0;turn=0
while True:
 turn+=1;v+=6
 if v>=20:break
 v-=2
ck(63,turn);ck(64,len(list(range(0,301,50)))+len(list(range(0,300,50))))
sol=[(a,b) for a,b in itertools.product(range(901),range(0,901,50)) if 2*a+3*b==900 and 2*a+b==500];assert sol==[(150,200)];ck(65,3*sol[0][0]+2*sol[0][1])
sol=[m for m in range(501) if 3*m+100==2*m+400];assert len(sol)==1;ck(66,4*sol[0])
placements=[]
for positions in itertools.product([-1,0,1],repeat=3):
 if sum(a*b for a,b in zip(positions,[1,3,9]))==7:placements.append(positions)
assert placements==[(1,-1,1)];ck(67,'benda bersama 3 g di satu sisi;9 g bersama 1 g di sisi lain')
assert not any(400*k<=1000 and 400*(5-k)<=1000 for k in range(6));ck(68,'tidak; tiap kotak hanya muat dua kantong sehingga total hanya empat')
actual_box=350-100;actual_full=950-100;fruit=actual_full-actual_box;ck(69,100+actual_box+fruit//2)
sol=[(a,b,c) for a,b,c in itertools.product(range(0,1101,100),repeat=3) if a+b==900 and b+c==1100 and a+c==1000];assert len(sol)==1;ck(70,max(sol[0]))
ck(71,hm(9*60+3-8+35));ck(72,hm(10*60+40+5+7));ck(73,hm(15*60+10-55-10-15));ck(74,hm(8*60+40+3*18+2*5))
a=set(range(12,109,12));b=set(range(18,109,18));ck(75,hm(7*60+min(a&b)))
ck(76,len(set(range(4,31,4))&set(range(6,31,6))));ck(77,abs(sum([25,15,20])-sum([10,5,35])));ck(78,hm(9*60-sum([12,8,25,5])));ck(79,hm((23*60+35+50)%(24*60))+' hari berikutnya')
normal_end=8*60+2*30+10;fastest_new=8*60+15+60;assert fastest_new-normal_end==5;ck(80,'tidak; walau jeda dihapus, masih selesai 5 menit terlambat')
sol=[(b+20,b,b-20) for b in range(21,100) if b+20+b+b-20==180];assert len(sol)==1;ck(81,min(sol[0]))
n=max(n for n in range(10) if n*(30+2)<=200);ck(82,f'{n} potong dan {200-n*(30+2)} cm')
n=250//(24+6);ck(83,f'{n} gelang dan {250-n*(24+6)} cm');ck(84,(100//4)*3-2*5);ck(85,120+80-70-50)
sol=[n for n in range(1,101) if n%12==0 and n//3-n//4==5];assert len(sol)==1;ck(86,sol[0]);ck(87,len(list(range(15,90,15))))
pairs=[(a+b,n) for (a,n1),(b,n2) in itertools.combinations([(600,'A'),(450,'B'),(550,'C')],2) for n in [f'{n1} dan {n2}'] if a+b>=1000];best=min(pairs);assert best==(1000,'B dan C');ck(88,'B dan C dengan total 1.000 m')
ck(89,2*(2*350-200));book=(1750-250)//6;ck(90,250+4*book)
sol=[(box,cake) for box,cake in itertools.product(range(651),range(201)) if box+5*cake==650 and box+3*cake==450];assert len(sol)==1;ck(91,sol[0][0])
sol=[a+b for a,b in itertools.product(range(5),repeat=2) if a*300+b*200==1000];ck(92,min(sol));ck(93,next(n for n in range(601) if 900-n==300+n))
book=800//4;box=550-2*book;ck(94,box+3*book)
sol=[(big,small) for big,small in itertools.product(range(0,701,50),repeat=2) if 2*big+2*small==2000-600 and big-small==200];assert len(sol)==1;ck(95,sol[0][0]);ck(96,hm(9*60+sum([20,15,25])+2*5));ck(97,hm(12*60+(100//50)*60));ck(98,'15 jam 30 menit');assert 24*60+8*60+15-(16*60+45)==15*60+30
ck(99,len(set(range(5,41,5))|set(range(8,41,8))))
# Exhaust both possible tool orders. Preparation may run in parallel; cleanup overlaps the other use.
finishes=[]
for first,last in [(25,35),(35,25)]:
 first_finish=10+first+5;last_finish=10+first+last+5;finishes.append(max(first_finish,last_finish))
assert min(finishes)==75;ck(100,hm(11*60-min(finishes)))
print(json.dumps({'models':len(models),'all_passed':True,'answers':models},ensure_ascii=False,indent=2))
