"""Finite selected mathematical checks; does not certify all semantic review."""
from itertools import product,combinations
checks=[]
def ok(label,result):
 assert result,label
 checks.append(label)
def rep(s,n):return(s*((n+len(s)-1)//len(s)))[:n]
s='ABABAABB';target='ABABABAB'
a=list(s);a[5],a[6]=a[6],a[5];ok('61 one adjacent swap', ''.join(a)==target and s!=target)
s='AABBAABB';subs=[''.join(s[i]for i in ix)for k in range(1,9)for ix in combinations(range(8),k)];alts=[v for v in subs if v[0]=='A'and v[-1]=='B'and all(a!=b for a,b in zip(v,v[1:]))];ok('62 max remaining4',max(map(len,alts))==4)
def subseq(s,t):
 it=iter(t);return all(any(c==d for d in it)for c in s)
ok('63 min inserted2',min(n-4 for n in range(4,12)if subseq('AABB',rep('AB',n))and rep('AB',n)[-1]=='B')==2)
ok('64 even ring after insert',all(a!=b for a,b in zip('ABABAB','BABABA')))
ok('65 one delete',rep('ABC',10)[:-1]=='ABC'*3)
ok('66 restricted shortest3',[m for m in ['A','AB','ABA']if rep(m,7)=='ABAABAA']==['ABA'])
ok('67 hidden4 thenBC',rep('ABC',8)[4:6]=='BC')
p=rep('AB',6);q='ABAABB';ok('68 firstdifference4',next(i+1 for i,(a,b)in enumerate(zip(p,q))if a!=b)==4)
ok('69 interleave',list(sum(zip([1,2,3,4],[10,9,8,7]),()))==[1,10,2,9,3,8,4,7])
c=[(i%2,i%3)for i in range(7)];ok('70 first return7',c.index(c[0],1)==6)
ok('71 counts8/15',rep('ABB',23).count('A')==8 and rep('ABB',23).count('B')==15)
ok('72 lackblue2',rep('RBB',30).count('B')-18==2)
ok('73 selectedevens3/6',rep('ABB',18)[1::2].count('A')==3)
ok('74 min2prints',min(k for k in range(1,4)for ps in product(['AB','ABAB'],repeat=k)if ''.join(ps)=='ABABAB')==2)
ok('75 min2extend',next(k for k in range(4)if(rep('ABC',10+k)[-1]+rep('ABC',10+k)[0])in ['AB','BC','CA'])==2)
ok('76 decisiontree unique',len({(rep(m,3)[1],rep(m,3)[2])for m in ['AB','AAB','ABB']})==3)
s=rep('AAB',9)[::-1];ok('77 reverse and move',s[1:]+s[0]==rep('AAB',9))
s=rep('ABC',9);ok('78 firstrotation3',next(k for k in range(1,10)if s[k:]+s[:k]==s)==3)
ok('79 swap4As',rep('AAB',12).count('B')==4)
ok('81 counts5/6',rep('AB',10).count('A')==5 and rep('AABB',10).count('A')==6)
s=rep('ABB',12);ok('82 four pairs',sum(s[i:i+2].count('A')==1 for i in range(0,12,2))==4)
ok('87 maxmotif3',max(n for n in range(8)if 2*n<=7 and n<=4)==3)
s=list(rep('CB',12));s[2::3]=['D']*4;ok('88 Cremaining4',s.count('C')==4)
s=rep('ABC',9);ok('90 bothconditions3',sum(c!='A'and (i+1)%2==0 for i,c in enumerate(s))==3)
ok('92 expanded16',sum(2 if c=='R'else 1 for c in rep('RBB',12))==16)
s='QQP'*4;ok('93 lastsectiontwoP',[s[i:i+4].count('P')for i in range(0,12,4)]==[1,1,2])
ok('95 need9spaces',len('A'*10)-1==9)
ok('96 simultaneous2',len(set([1,3,5,7,9])&set([1,4,7,10]))==2)
s=rep('ABC',12);ok('97 evenB2oddB2',sum(c=='B'and(i+1)%2==0 for i,c in enumerate(s))==2 and sum(c=='B'and(i+1)%2 for i,c in enumerate(s))==2)
ok('98 length15',(3+5)+(3+5-1)==15)
s=rep('ABB',9);ok('99 endsallB',[s[i-1]for i in [5,8,9]]==['B']*3)
ok('100 onlyPPP',[ps for ps in product(['AB','BA','AA'],repeat=3)if''.join(ps)==rep('AB',6)]==[('AB','AB','AB')])
print(f'{len(checks)} finite aspects PASS')
