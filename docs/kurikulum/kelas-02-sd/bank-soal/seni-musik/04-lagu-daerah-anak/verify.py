"""Pemeriksaan terbatas susunan, sumber, dan hitungan latihan; bukan penilaian audio."""
from itertools import permutations,product,combinations
from collections import deque
checks=0
def ck(n,x,y):
 global checks
 assert x==y,(n,x,y)
 checks+=1
# T Tokecang, A Ampar, N Anak Kambing; J Jawa Barat, K Kalsel, N NTT.
def swapdist(s,t):
 seen={s};q=deque([(s,0)])
 while q:
  x,d=q.popleft()
  if x==t:return d
  for i,j in combinations(range(len(x)),2):
   y=list(x);y[i],y[j]=y[j],y[i];y=tuple(y)
   if y not in seen:seen.add(y);q.append((y,d+1))
ck(61,swapdist(tuple('KNJ'),tuple('JKN')),2)
ck(62,[''.join(x)for x in permutations('TAN')if x[0]!='N'and x[-1]!='A'and x.index('T')<x.index('N')],['TAN','ATN'])
ck(64,[s for s in'TAN'if sum([s!='T',s!='A',s=='T'])==1],['A'])
ck(66,(len(set('TA')|set('AN')),len('TA')),(3,2))
ability={'R':'AM','D':'ME','N':'AE'}
ck(67,[s for s in permutations('AME')if s[1]=='E'and all(role in ability[who]for who,role in zip('RDN',s))],[tuple('MEA')])
# Independent snapshots preserve old accompaniment.
p=('Nia','tepuk');q=p;p=('Nia','marakas');q=('Oki',q[1])
ck(69,(p,q),(('Nia','marakas'),('Oki','tepuk')))
presentations={'P':('A','B',1),'Q':('A','B',3),'R':('A','C',1),'S':('D','B',1)}
ck(70,[pair for pair in combinations('PQRS',2)if presentations[pair[0]][:2]==presentations[pair[1]][:2]and presentations[pair[0]][2]!=presentations[pair[1]][2]],[('P','Q')])
ck(71,[i+1for i in range(4)if (s:='ABAB'[:i]+'ABAB'[i+1:])[0]==s[-1]and set(s)==set('AB')],[1,4])
s=list('JKN');s[0],s[2]=s[2],s[0];s[1],s[2]=s[2],s[1]
ck(72,(''.join(s),sum(a!=b for a,b in zip(s,'JKN'))),('NJK',3))
fields=[set('JD'),set('JA'),set('DA')]
ck(73,[k for k in range(1,4)if any(all(set().union(*(fields[i]for i in subset if i!=drop))==set('JDA')for drop in subset)for subset in combinations(range(3),k))],[3])
ck(74,swapdist(tuple('TN A'.replace(' ','')),tuple('NTA')),1)
schedules=[s for s in set(permutations('TTNA'))if s.index('N')>=2 and any(s[i]==s[i+1]=='T'for i in[0,2])]
ck(75,{i//2for s in schedules for i in range(4)if s[i]=='T'},{0})
ck(76,((6//2)%4,6*2,6*1),(3,12,6))
coverage={'A':set('J'),'B':set('D'),'C':set('M'),'D':set('JD')}
ck(78,[pair for pair in combinations('ABCD',2)if set().union(*(coverage[k]for k in pair))==set('JDM')],[('C','D')])
ck(79,(4+4+3)-(4+3),4)
ck(80,len([s for s in permutations('TAN',2)if s[0]!='N']),4)
ck(82,[s for s in permutations('BMD')if s[0]=='M'and s[1]!='B'and s[2]in'BD'],[tuple('MDB')])
ck(83,([ 'ABA'[i-1]for i in[3,1,2]], [i+1for i,(a,b)in enumerate(zip('AAB','ABA'))if a!=b]),(list('AAB'),[2,3]))
ck(85,[''.join(s)for s in permutations('ABC')if s.index('A')<s.index('B')and s.index('C')!=s.index('A')+1],['ABC','CAB'])
original={'singer':'Nia','inst':'tepuk','day':'Senin'};state=original.copy();state.update(singer='Oki',day='Selasa');state.update(singer='Nia',inst='marakas')
ck(86,{k for k in original if original[k]!=state[k]},{'inst','day'})
ck(87,({1,2,3}-{1,2},{1,2,3}-{2,3}),({3},{1}))
ck(88,{len({{'T':'J','A':'K','N1':'N','N2':'N'}[s]for s in pair})for pair in combinations(['T','A','N1','N2'],3)if len({s[0]for s in pair})==3},{3})
root={'Nia':'nenek','Oki':'Nia','Raka':'guru','Sita':'guru'}
def origin(k):
 while k in root:k=root[k]
 return k
ck(89,({origin(k)for k in root},origin('Oki')==origin('Nia')),({'nenek','guru'},True))
ck(91,max(5-k for k in range(1,6)if set('ABACB'[:k])==set('ABC')),1)
needed={(song,kind)for song in'AB'for kind in['intro','meaning']}|{(s,v)for s in'AB'for v in['family','school']}
ck(92,len(needed-{('A','intro'),('A','family'),('B','meaning')}),5)
s=list('ABC')
for i,j in[(0,1),(1,2),(0,2)]:s[i],s[j]=s[j],s[i]
ck(94,(''.join(s),sum(a==b for a,b in zip(s,'ABC'))),('ACB',1))
ck(95,[s[::-1]for s in permutations('TAN')if s[0]=='T'and s.index('N')<s.index('A')],[tuple('ANT')])
versions=['ABC','ADC','EBC']
ck(96,[pair for pair in combinations(range(3),2)if len({tuple(s[i]for i in pair)for s in versions})==3],[(0,1)])
ability={'N':'BD','O':'DM','R':'MP','S':'PB'}
ck(97,[s for s in permutations('BDMP')if s[0]!='B'and all(job in ability[who]for who,job in zip('NORS',s))],[tuple('DMPB')])
# Decision-tree minimax for six orders and permitted position-title questions.
worlds=frozenset(permutations('TAN'))
from functools import lru_cache
@lru_cache(None)
def queries(ws):
 if len(ws)<=1:return 0
 best=10
 for pos,title in product(range(3),'TAN'):
  a=frozenset(s for s in ws if s[pos]==title);b=ws-a
  if a and b:best=min(best,1+max(queries(a),queries(b)))
 return best
ck(98,queries(worlds),3)
ck(99,[ (family_day,marakas_day)for family_day,marakas_day in product([0,1],repeat=2)if family_day!=0 and 1-marakas_day<marakas_day],[(1,1)])
covers={'A':{1,2},'B':{2,3},'C':{3,4}}
ck(100,[pair for pair in combinations('ABC',2)if set().union(*(covers[k]for k in pair))=={1,2,3,4}],[('A','C')])
print(f'{checks} pemeriksaan model terbatas lulus')
