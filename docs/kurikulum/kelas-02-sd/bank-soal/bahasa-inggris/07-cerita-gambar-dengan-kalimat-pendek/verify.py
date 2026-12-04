"""Aspek terhingga pada cerita; bahasa, maksud dan mutu inferensi tetap dikurasi manual."""
from itertools import permutations,product
checks=[]
def check(n,ok):
 assert ok,n
 checks.append(n)
#62 item flow and separate bag identity, no transfer caused by another item's departure.
book_holder='Lina';book_holder='Nara';bags={'Lina':'Lina','Nara':'Nara'};goes_home='Lina'
check(62,book_holder=='Nara'and bags[goes_home]=='Lina')
orders=[p for p in permutations('PQRS')if p.index('P')<p.index('R')<p.index('Q')<p.index('S')];check(64,orders==[('P','R','Q','S')])
#66 two observations compatible with one pickup OR two, model hand release and pickup.
histories=[]
for release,repick in product([False,True],repeat=2):
 holding=True;pickups=1
 if release:holding=False
 if repick and not holding:holding=True;pickups+=1
 if holding:histories.append(pickups)
check(66,set(histories)=={1,2})
fruit={'apple':'Sita','banana':'Rani'};fruit['apple']='Rani';intermediate=dict(fruit);fruit['banana']='Sita';check(70,len([x for x,v in intermediate.items()if v=='Rani'])==2 and fruit=={'apple':'Rani','banana':'Sita'})
owner={'pen':'Maya'};holder={'pen':'Maya'};holder['pen']='Seno';check(71,owner['pen']=='Maya'and holder['pen']=='Seno')
#75 same book returned then lent again; number of physical books unchanged.
books={'Sita_book':{'owner':'Sita','holder':'Sita'},'Nara_book':{'owner':'Nara','holder':'Sita'}}
books['Nara_book']['holder']='Nara';middle=sum(v['holder']=='Sita'for v in books.values());books['Nara_book']['holder']='Sita';check(75,middle==1 and sum(v['holder']=='Sita'for v in books.values())==2 and {v['owner']for v in books.values()}=={'Sita','Nara'})
#77 actor AND event type AND bounded interval needed.
events=[(9*60+7,'Raka','open'),(9*60+4,'Raka','open'),(9*60+7,'Nuri','open'),(9*60+7,'Raka','hold_key')]
check(77,[i for i,(t,who,act)in enumerate(events)if 9*60+5<t<9*60+10 and who=='Raka'and act=='open']==[0])
owner={'blue':'Tia','red':'Rani'};possible=[n for n in ['Tia','Rani']if owner['red']==n];check(79,possible==['Rani'])
orders=[p for p in permutations('LMNK')if p.index('L')<p.index('M')and p.index('N')<p.index('M')and p.index('M')<p.index('K')];check(80,set(orders)=={('L','N','M','K'),('N','L','M','K')})
#82 selecting an explicit owner and independent closer, four candidate rewrites.
rewrites=[('Sinta','Rara'),(None,'Sinta'),('Rara',None),('Sinta','Sinta')];check(82,[i for i,(owner,actor)in enumerate(rewrites)if owner=='Sinta'and actor=='Rara']==[0])
repairs=[('library',9*60+30,'Dita','original'),('home',9*60+45,'Dita','original'),('home',9*60+30,'Nuri','original'),('home',9*60+30,'Dita','blue_cover')]
check(84,[i for i,(loc,t,reader,cover)in enumerate(repairs)if not(9*60<=t<=10*60)or loc=='library']==[0])
#86 stable container ID with two locations and different carriers.
box={'id':1,'loc':'start','carrier':None,'closed':True,'contains':'toy robot'};box.update(loc='classroom',carrier='Rina');box.update(loc='library',carrier='Nara');box['closed']=False
check(86,(box['id'],box['loc'],box['carrier'],box['contains'],box['closed'])==(1,'library','Nara','toy robot',False))
edges=[('Rafi','X'),('X','Rafi')];check(88,len(set(sum(([a,b]for a,b in edges),[])))==2 and edges[0]==tuple(reversed(edges[1])))
#90 direction of the two verbs, which the source explicitly glosses.
borrow=('Edo','Lila');lend=('Lila','Edo');return_original=('Lila','Edo');check(90,return_original==tuple(reversed(borrow))and return_original!=tuple(reversed(lend)))
presence={'Cila':(-1,1),'Ani':(-1,4),'Beni':(3,4)};plant_time=2;check(91,[name for name,(a,b)in presence.items()if a<plant_time<b]==['Ani'])
#94 pencil owners are listeners in each utterance, then both items returned.
owners={'red':'Fajar','blue':'Dita'};holders={'red':'Dita','blue':'Fajar'}
for colour in holders:holders[colour]=owners[colour]
check(94,holders=={'red':'Fajar','blue':'Dita'})
#95 one artifact, different creation/mounting role sets.
posters={'poster1':{'creators':{'Ina'},'mounters':{'Ina','Oki'}}};check(95,len(posters)==1 and posters['poster1']['creators']!={ 'Ina','Oki'}and len(posters['poster1']['mounters'])==2)
#96 repeat of joint reading requires an earlier joint reading event, not one reader or closed book.
prior_events=[({'Mila','Arif'},'read'),({'Mila'},'read'),({'Arif'},'hold_closed_book'),({'Mila','Arif'},'arrive')];check(96,[i for i,(who,act)in enumerate(prior_events)if who=={'Mila','Arif'}and act=='read']==[0])
events=[('Monday','Bimo'),('Tuesday','Bimo_red_hat')];aliases={'Bimo':'Bimo','Bimo_red_hat':'Bimo'};check(97,len(events)==2 and len({aliases[p]for _,p in events})==1)
#100 contents swap before carrying; box stays closed, no observation of its contents by teacher.
contents={'box':'red','bag':'blue'};contents['box'],contents['bag']=contents['bag'],contents['box'];locations={'box':'teacher','bag':'home'};check(100,contents['box']=='blue'and contents['bag']=='red'and locations['box']=='teacher'and locations['bag']=='home')
print('PASS',len(checks),'bounded aspects',checks)
