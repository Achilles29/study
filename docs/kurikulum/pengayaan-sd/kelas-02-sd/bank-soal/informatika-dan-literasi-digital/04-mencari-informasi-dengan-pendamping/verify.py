"""Finite checks for explicitly defined miniature catalogs and reading plans."""
from itertools import combinations,product
checks=[]
def ck(n,ok):
 assert ok,n
 checks.append(n)
def search(titles,query):
 words=set(query.casefold().split())
 return[k for k,v in titles.items()if words<=set(v.casefold().split())]
t={'A':'Bunga di Kebun','B':'Kebun Sayur','C':'Bunga Kertas'}
ck(35,search(t,'bunga')==['A','C'])
t={'A':'Kebun Bunga Sekolah','B':'Kebun Sayur Sekolah','C':'Kebun Bunga Rumah','D':'Kebun Sayur Rumah'}
words=set(' '.join(t.values()).casefold().split());unique=[]
for n in range(1,4):
 for ss in combinations(sorted(words),n):
  if search(t,' '.join(ss))==['A']:unique.append(ss)
ck(62,min(map(len,unique))==2 and search(t,'bunga sekolah')==['A'])
ck(64,len(set('ABCD')|set('CDEF'))==6)
cover={'P':set('BL'),'Q':set('LW'),'R':set('BW')}
plans=[ss for n in range(1,4)for ss in combinations(cover,n)if set.union(*(cover[k]for k in ss))==set('BLW')]
ck(65,min(map(len,plans))==2 and len([ss for ss in plans if len(ss)==2])==3)
cover={'P':set('B'),'Q':set('L'),'R':set('BL')};cost={'P':1,'Q':1,'R':3}
plans=[(sum(cost[k]for k in ss),len(ss),ss)for n in range(1,4)for ss in combinations(cover,n)if set.union(*(cover[k]for k in ss))==set('BL')]
ck(66,min(plans)==(2,2,('P','Q')))
ck(67,search({'P':'Alamat Rumah Baca','Q':'Jadwal Taman Bacaan'},'alamat jadwal')==[])
order=list('ABCD');matches=set('BD')
ck(69,([k for k in order[:2]if k in matches],[k for k in order if k in matches][:2])==(['B'],['B','D']))
t={'A':'Kebun Bunga','B':'Kebun Sayur','C':'Kolase Bunga','D':'Kolase Daun'}
ck(70,[q for q in ['kebun','bunga','kolase','daun']if search(t,q)==['A','B']]==['kebun'])
t={'A':'Rumah Baca Soka','B':'Taman Bacaan Soka','C':'Rumah Baca Nusa'}
ck(73,search(t,'soka')==['A','B']and search(t,'rumah taman')==[])
# Need address+current Monday hours. R is explicitly invalid for both fields.
cover={'P':{'address'},'Q':{'hours'},'R':set()}
ck(75,[ss for ss in combinations(cover,2)if set.union(*(cover[k]for k in ss))=={'address','hours'}]==[('P','Q')])
classes={'P':(8,2,True),'Q':(9,1,False)}
ck(77,[k for k,(start,duration,materials)in classes.items()if start+duration<=10 and materials]==['P'])
ck(79,set('AB')&set('BC')=={'B'})
t={'A':'Foto Daun Kolase','B':'Daun Mangga','C':'Langkah Daun Kolase'}
ck(82,search(t,'daun')[:2]==['A','B']and search(t,'daun kolase')[:2]==['A','C']and all(search(t,'daun '+q)!=['A','C']for q in['foto','langkah','mangga']))
t={'A':'Bunyi Hujan','B':'Bunyi Seruling','C':'Gambar Seruling','D':'Membuat Seruling'}
ck(86,search(t,'bunyi seruling')==['B'])
ck(89,(set('PQR')&set('QRS'))&{'Q'}=={'Q'})
ck(91,set('ABC')&set('BC')&set('CD')=={'C'})
t={'A':'Bahan Perahu Kertas','B':'Langkah Perahu Kertas','C':'Foto Perahu Kayu'}
ck(93,search(t,'bahan langkah')==[]and search(t,'perahu kertas')==['A','B'])
cover={'P':set('WL'),'Q':set('T'),'R':set('C')}
ck(94,[ss for ss in combinations(cover,2)if set.union(*(cover[k]for k in ss))>=set('WLT')]==[('P','Q')])
ck(95,search({'P':'Belajar dari Kebun'},'kolase')==[])
sigs={'P':(True,True),'Q':(True,False),'R':(False,True),'S':(False,False)}
ck(100,[k for k,v in sigs.items()if v==(False,True)]==['R']and len(set(sigs.values()))==4 and all(len({v[j]for v in sigs.values()})==2 for j in[0,1]))
print(f'{len(checks)} finite aspects passed: '+','.join(map(str,checks)))
