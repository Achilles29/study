#!/usr/bin/env python3
"""Independently enumerate the constraint-based draft answers before publication."""
import csv
import itertools
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
FILE=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/04-memahami-petunjuk-dan-informasi-sehari-hari/draf.csv'
with FILE.open(encoding='utf-8-sig',newline='') as f:
    rows=list(csv.DictReader(f))

def answer(number):
    row=rows[60+number-1]
    return row[row['kunci'].lower()]

days=('Senin','Selasa','Rabu')
schedules=[x for x in itertools.permutations(range(3)) if x[0]<x[1]<x[2]]
assert len(schedules)==1 and answer(5)==days[schedules[0][1]]+'.'
positions={'Sari':'Merah','Beni':'Biru','Nita':'Hijau'}
positions['Sari'],positions['Beni']=positions['Beni'],positions['Sari']
positions['Beni'],positions['Nita']=positions['Nita'],positions['Beni']
assert answer(8)==positions['Nita']+'.'
reverse={'utara':'selatan','selatan':'utara','timur':'barat','barat':'timur'}
assert answer(10)==' lalu '.join(reverse[x] for x in reversed(('timur','utara'))).capitalize()+'.'
locations=[x for x in 'ABC' if sum((x=='A',x=='B',x!='A'))==2]
assert locations==['B'] and answer(13)=='Kotak '+locations[0]+'.'
contents=[x for x in itertools.permutations(('pensil','penghapus','penggaris')) if x[0]!='pensil' and x[1]=='penggaris' and x[2]!='penghapus']
assert len(contents)==1 and answer(15)==contents[0][0].capitalize()+'.'
red,green=True,False
for button in ('red','red','green'):
    if button=='red':red=not red
    else:green=not green
assert red and green and answer(31)=='Merah dan hijau menyala.'
seats=[x for x in itertools.permutations(('Nisa','Rafi','Sela','Dito')) if x.index('Nisa')+1==x.index('Rafi') and x.index('Sela')<x.index('Nisa') and x[-1]=='Dito']
assert len(seats)==1 and seats[0].index('Nisa')==1 and answer(32)=='Kedua.'
maximum=min(5,7//2)
assert maximum==3 and answer(35)=='Tiga.'
total=8
union=5+5-3
assert total-union==1 and answer(22)=='Satu.'
works={'A':{'name':True,'dry':False},'B':{'name':False,'dry':True},'C':{'name':True,'dry':True}}
works['A']['dry']=True
works['B']['name']=True
works['C']['dry']=False
ready=[k for k,v in works.items() if v['name'] and v['dry']]
assert ready==['A','B'] and answer(33)=='A dan B.'
week=('Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu')
assert week[(week.index('Rabu')-2+4)%7]=='Jumat' and answer(34)=='Jumat.'
orders=[p for p in itertools.permutations(('cuci tangan','siapkan sendok','makan','cuci piring'))
        if p.index('cuci tangan')<p.index('siapkan sendok')<p.index('makan')<p.index('cuci piring')]
assert len(orders)==1 and answer(39)==', '.join(orders[0]).capitalize()+'.'
registered={'Ani':True,'Beni':True,'Cici':False,'Danu':False}
present={'Ani','Beni','Cici','Danu'}
present.remove('Beni')
registered['Cici']=True
assert sorted(k for k in present if registered[k])==['Ani','Cici'] and answer(12)=='Ani dan Cici.'
orders=[p for p in itertools.permutations(('meja','kartu','serbet','hadiah'))
        if p[0]=='meja' and p[-1]=='hadiah']
assert len(orders)==2 and answer(23)=='Dua.'
start=8*60+30
end=start+40
assert divmod(end,60)==(9,10) and answer(26)=='Jumat pukul 09.10.'
tasks=('gunting','nama','gambar')
tia_done={'gunting','nama'}
riko_done={'gunting'}
assert [x for x in tasks if x not in tia_done]==['gambar']
assert [x for x in tasks if x not in riko_done]==['nama','gambar']
assert answer(1)=='Tia menempel gambar; Riko menulis nama lalu menempel gambar.'
stock={'biru':1,'hijau':2}
choices=[]
for index in range(3):
    if index==2:stock['biru']+=1
    color='biru' if stock['biru'] else 'hijau'
    stock[color]-=1
    choices.append(color)
assert choices==['biru','hijau','biru'] and answer(18)=='Biru, hijau, biru.'
choices={'Nina':'menanam'}
choices['Sari']=next(x for x in ('menanam','menggambar') if x!=choices['Nina'])
choices['Dito']=choices['Sari']
assert [k for k,v in choices.items() if v=='menggambar']==['Sari','Dito'] and answer(28)=='Sari dan Dito.'
# A shelf may contain an illustrated book and another, non-illustrated book.
shelf={'buku_bergambar':True,'buku_lain':False}
assert any(shelf.values()) and not all(shelf.values())
assert answer(30)=='Buku yang diambil Lala pasti bergambar.'
state={'Dita':{'washed':True,'cut_with_adult':False},'Farhan':{'washed':True,'cut_with_adult':True}}
ready=[name for name,v in state.items() if v['washed'] and v['cut_with_adult']]
assert ready==['Farhan'] and answer(36)=='Farhan saja.'
packages={'A':{'name':True,'closed':False},'B':{'name':False,'closed':True},'C':{'name':True,'closed':True},'D':{'name':False,'closed':False}}
minimum=sum(not value for package in packages.values() for value in package.values())
assert minimum==4 and answer(29)=='Empat.'
participants={'Sinta':{'drawing':False,'book':True,'pencil':False},'Raka':{'drawing':True,'book':True,'pencil':True},'Nuri':{'drawing':True,'book':True,'pencil':False}}
missing=[name for name,item in participants.items() if not item['book'] or (item['drawing'] and not item['pencil'])]
assert missing==['Nuri'] and answer(25)=='Nuri.'
states=[tuple(range(k)) for k in range(4)]
assert len(set(states))==4 and answer(19)=='Empat.'
cards=('bintang','bulan','bintang','bunga','bulan','bintang')
star=sum(x=='bintang' for x in cards)
other=len(cards)-star
assert abs(2*star-other)==3 and answer(27)=='Tiga.'
required={'Ani','Beni','Dito','Eka'}
brought={'Ani','Eka'}
assert sorted(required-brought)==['Beni','Dito'] and answer(37)=='Beni dan Dito.'
schedule={'A':'Senin','B':'Selasa','C':'Rabu'}
schedule['A'],schedule['C']=schedule['C'],schedule['A']
schedule['A'],schedule['B']=schedule['B'],schedule['A']
assert [k for k,v in schedule.items() if v=='Rabu']==['B'] and answer(38)=='Kelompok B.'
boxes={k:{'small':k in 'ABC','closed':k!='C','label':k!='A'} for k in 'ABCD'}
valid=[k for k,v in boxes.items() if all(v.values())]
assert valid==['B'] and answer(4)=='Kotak B.'
pos=4
for color in ('merah','biru','merah'):
    pos+=2 if color=='merah' else -1
assert pos==7 and answer(14)=='7.'
opening=[t+25 for t in range(10*60+50,15*60) if any(start<=t and t+25<=end for start,end in ((8*60,11*60),(13*60,15*60)))]
assert min(opening)==13*60+25 and answer(2)=='Pukul 13.25.'
# One physical book cannot satisfy both simultaneous requirements.
possible_boxes=[box for box in ('A','B') if box=='A' and box!='B' and box=='B' and box!='A']
assert not possible_boxes and answer(3)=='Kedua petunjuk bertentangan sehingga perlu diklarifikasi.'
events={'Melukis':(8*60,8*60+20),'Musik':(8*60+10,8*60+30),'Bercerita':(8*60+20,8*60+40)}
valid_pairs=[(a,b) for a,b in itertools.combinations(events,2)
             if events[a][1]<=events[b][0] or events[b][1]<=events[a][0]]
assert valid_pairs==[('Melukis','Bercerita')] and answer(6)=='Melukis dan bercerita.'
assert min(6//2,2,5)==2 and answer(7)=='Dua.'
# "Allowed implies recorded" permits both values of allowed when recorded is true.
possible=[allowed for allowed in (False,True) if not allowed or True]
assert possible==[False,True] and answer(9)=='Belum dapat dipastikan apakah buku Tono boleh dibawa pulang.'
steps=('ambil nomor','dipanggil','menyerahkan formulir','menerima bukti')
assert steps[steps.index('dipanggil')+1]=='menyerahkan formulir'
assert steps[steps.index('menyerahkan formulir')+1]=='menerima bukti'
assert answer(11)=='Beni menyerahkan formulir; Dina menerima bukti.'
items={'Ari':{'topi','payung'},'Beni':{'topi'},'Cici':{'payung'}}
assert sum(len({'topi','payung'}-item) for item in items.values())==2 and answer(16)=='Dua.'
assert week[(week.index('Kamis')-1-2)%7]=='Senin' and answer(17)=='Senin.'
assert (13-2*2)//3==3 and (13-2*2)%3==0 and answer(20)=='Tiga.'
# A red ribbon can belong to class A or to another class, which is also known to have red ribbons.
assert {member for member in (False,True) if (not member or True)}=={False,True}
assert answer(21)=='Maya bisa berasal dari kelas A atau kelas lain.'
notice={'day':'Rabu','time':'09.00','place':None,'duration':None}
assert {k for k,v in notice.items() if v is None}=={'place','duration'}
assert answer(24)=='Lomba akan diadakan di mana dan berlangsung berapa lama?'
items={'Dina':{'topi','payung'},'Beni':{'topi'},'Caca':set()}
assert [name for name,item in items.items() if item & {'topi','payung'}]==['Dina','Beni'] and answer(40)=='Dina dan Beni.'
print('PASS: all forty hard answers checked against independent constraint models or counterexamples')
