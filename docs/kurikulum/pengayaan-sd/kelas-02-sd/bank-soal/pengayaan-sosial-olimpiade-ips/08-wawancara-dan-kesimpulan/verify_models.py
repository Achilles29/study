"""Aspek terhingga catatan rekaan, bukan pengganti kurasi makna percakapan."""
from pathlib import Path
from itertools import product,permutations,combinations
from collections import Counter
import hashlib,json
P=Path(__file__).parent
assert hashlib.sha256((P/'impor.csv').read_bytes()).hexdigest()=='73808217e9de4ff48aafd95478b19125c713f3b2e99e5924415840aabfdded39'
r=[]
def ck(n,value,expected):
 assert value==expected,(n,value,expected)
 r.append({'number':n,'actual':value,'expected':expected,'passed':True})
# The original finite model assumed exclusive locations without the premise in the stem.
# Revision 61 makes that restriction explicit; keep this precondition with the enumeration.
import csv
row61=list(csv.DictReader((P/'impor.csv').open(encoding='utf-8-sig')))[60]
assert 'Rani dan Sari kemarin masing-masing hanya membaca di tempat yang disebut pada kartu.' in row61['soal']
ck(61,[sorted(Counter(['library','home',b]).values())for b in ['home','library']],[[1,2],[1,2]])
initial=[{'bench','tree'},{'tree','path'},{'tree','pond'}]
after=[initial[0],initial[1],{'pond'}]
ck(62,[sorted(set.intersection(*initial)),sorted(set.intersection(*after)),sum('tree'in x for x in after)],[['tree'],[],2])
ck(63,[[3+(last=='AM'),3+(last=='PM')]for last in ['AM','PM']],[[4,3],[3,4]])
records=[('A',False,None),('B',True,None),('C',True,'near')]
ck(65,[who for who,visited,reason in records if visited and reason is None],['B'])
ck(66,(4+1)%7,5) # Monday0; Friday4 -> Saturday5, not quote-copy Monday+1
private_permissions=[{'teacher','name','answer'},{'teacher','answer'},{'teacher'}]
ck(67,[{'public','name','answer'}<=perms for perms in private_permissions],[False,False,False])
ck(68,max(c for c in range(1,8)for d in range(1,8)if 1+1+c+d==7),4)
causes=['bench','near','near']
ck(69,next(i for i in range(1,len(causes))if causes[i]!=causes[i-1]),1)
ck(70,sorted({all([True,True,False,*unknown])for unknown in product([False,True],repeat=2)}),[False])
ck(71,{'all_favorite_readingroom':all(x=='readingroom'for x in ['park','library','park']),'all_accept_fallback':all([True,True,True])},{'all_favorite_readingroom':False,'all_accept_fallback':True})
slots={'A':{1,2},'B':{2},'C':{2,3}}
ck(73,[list(order)for order in permutations('ABC')if all(i+1 in slots[who]for i,who in enumerate(order))],[['A','B','C']])
choices={'A':{'park','library'},'B':{'park'},'C':{'library'}}
ck(74,[len(choices),sum(len(s)for s in choices.values())],[3,4])
events=[('Sat','plant'),('Sat','harvest'),('Sun','plant')]
ck(75,[len(set(events)),len({x[0]for x in events}),len({x[1]for x in events})],[3,2,2])
ck(76,all([True]*6+[False]),False) # seven-day every-morning claim only
parents={'Bima':['Rani'],'Sari':['Rani'],'Rani':[],'Danu':[]}
def roots(person):
 if not parents[person]:return {person}
 return set().union(*(roots(p)for p in parents[person]))
ck(78,sorted(set().union(*(roots(p)for p in parents))),['Danu','Rani'])
ck(79,{'none_ever':not any([True,False]),'all_answered':all([True,True,False])},{'none_ever':False,'all_answered':False})
identities=[('Rina','2A'),('Rina','2B')]
ck(80,[len({name for name,grade in identities}),len(set(identities))],[1,2])
ck(81,[(a,b)for a in [1,2]for b in [2,3]if a+b+2==6],[(1,3),(2,2)])
ck(82,[all([True,True,plants])for plants in [False,True]],[False,True])
ck(83,[all([True,True,c_pm])for c_pm in [False,True]],[False,True])
prefs={'Rani':'animal','Bima':'animal','Sari':'plant'};prefs['Bima']='plant'
ck(84,dict(sorted(Counter(prefs.values()).items())),{'animal':1,'plant':2})
ck(85,sorted({sum(votes)for votes in product([0,1],repeat=3)}),[0,1,2,3])
answers={'A':('P','shade'),'B':('Q','near'),'C':('P','near')}
ck(86,[list(pair)for pair in combinations(answers,2)if answers[pair[0]][0]==answers[pair[1]][0]and answers[pair[0]][1]!=answers[pair[1]][1]],[['A','C']])
# Public use / anonymous allowed / topic fits. None means unknown, not refusal.
# P already fails the known public-use limit; S already fails the known topic limit.
perm={'P':(False,None,True),'Q':(True,True,True),'R':(True,True,True),'S':(None,None,False)}
ck(87,[k for k,values in perm.items()if all(v is True for v in values)],['Q','R'])
ck(88,[4+(last=='AM')>2+(last=='PM')for last in ['AM','PM']],[True,True])
sources={'A':{'place','time'},'B':{'time','activity'},'C':{'place'}}
ck(89,[list(pair)for pair in combinations(sources,2)if sources[pair[0]]|sources[pair[1]]=={'place','time','activity'}],[['A','B'],['B','C']])
# B's preference is undetermined; first implication is already refuted by A.
ck(90,[(not((not False)and True),all((not came)or liked for came,liked in [(False,True),(True,b_likes)]))for b_likes in [False,True]],[(False,False),(False,True)])
ck(91,3+2,5)
activities=['plant','read','sew']
ck(92,[list(a)for a in permutations(activities)if a[0]!='plant'and a[1]=='sew'],[['read','sew','plant']])
library=[True,True,False];likes=[True,True,True]
ck(93,[all(not p or q for p,q in zip(library,likes)),all(not q or p for p,q in zip(library,likes))],[True,False])
# Two-generation reference in question96: parent of Danu, then parent's parent.
parent={'Danu':'Mira','Mira':'Grandmother'}
ck(96,[parent['Danu'],parent[parent['Danu']]],['Mira','Grandmother'])
ck(97,sorted({int(a_finished)+1+1 for a_finished in [False,True]}),[2,3])
worlds=[]
for choices in product(['H','T','HT'],repeat=4):
 if sum('H'in c for c in choices)==3 and sum('T'in c for c in choices)==3:worlds.append(choices)
ck(98,sorted({sum(c=='HT'for c in w)for w in worlds}),[2])
ck(99,[(0+1)%7,(1-1)%7],[1,0]) # Monday tomorrow Tuesday; Tuesday yesterday Monday
worlds=list(product([False,True],repeat=2)) # Pbright,Qfree
claim=lambda w:all(w)
def needed(ws,fields):
 if len({claim(w)for w in ws})==1:return 0
 return 1+min(max(needed([w for w in ws if w[i]==v],fields-{i})for v in [False,True]if any(w[i]==v for w in ws))for i in fields)
ck(100,needed(worlds,{0,1}),2)
print(json.dumps({'bounded_aspects':len(r),'results':r},ensure_ascii=False,indent=2))
