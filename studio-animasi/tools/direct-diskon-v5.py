"""Author direction for this episode; reusable execution lives in src/direction.js."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
e=json.loads((root.parent/'docs/studio-animasi/revision-5/diskon-staged.json').read_text())
e.update(schemaVersion=2,website='projectpintar.com',audioMix={'musicGain':.55},publishedPreview={'label':'Arsip edisi 03 · 31 detik · 480p'},staging={'bima':[-.66,.35,1.1],'nara':[.66,.35,1.1],'pijar':[0,.80,.0],'cipta':[-1.9,.35,-.6],'tegar':[-1.2,.35,-1.0],'rukun':[1.25,.35,-.8],'waskita':[1.95,.35,-.6]},props=[{'id':'harga','type':'counter','total':100,'initial':100,'unitValue':1000,'prefix':'Rp','title':'Harga awal','position':[0,1.5,2.2]}])
# Keep the established scene IDs; a separate opening may precede them.
shots=[next(s for s in e['shots'] if s['id']==f'shot-{i}') for i in range(1,10)]
cursor=0
for item in e['shots']:item['start']=round(cursor,3);cursor+=item['duration']
e['duration']=round(cursor,3)
for s in e['shots']:
    s['camera']='directed';s['gesture']='directed';s['expression']='directed';s['transition']={'type':'cut'};s['actors']={s['speaker']:{'expression':'curious','lookAt':s['listener']},s['listener']:{'expression':'neutral','lookAt':s['speaker']}};s['acting']=[];s['events']=[];s['cameraPlan']=[];s['display']={}
    s.pop('demo',None);s.pop('reaction',None)
    # Sentence/phrase subtitles follow measured words. Keep mathematical phrases together.
    tokens=s['text'].split();words=s['words'];chunks=[];begin=0
    for i,token in enumerate(tokens):
        length=len(' '.join(tokens[begin:i+1]));ending=token.endswith(('.', '?', '!'))
        if ending or length>57 or i==len(tokens)-1:
            end=i+1;start=s['voiceOffset']+words[min(begin,len(words)-1)]['start'];chunks.append({'start':round(max(0,start-.04),3),'text':' '.join(tokens[begin:end])});begin=end
    for i,c in enumerate(chunks):c['end']=chunks[i+1]['start'] if i+1<len(chunks) else s['duration']
    s['subtitles']=chunks

def cue(i,actor,word,expression=None,gesture=None,**kw):
    c={'actor':actor,'at':{'word':word,'offset':kw.pop('offset',0)},'duration':kw.pop('duration',.9),'intensity':kw.pop('intensity',.8)}
    if expression:c['expression']=expression
    if gesture:c['gesture']=gesture
    c.update(kw);shots[i]['acting'].append(c)
def cam(i,kind,at=0,**kw):shots[i]['cameraPlan'].append({'type':kind,'at':at,'transition':'cut',**kw})
cam(0,'two');cue(0,'bima','yakin','happy','beat',accent=True);cue(0,'bima','tujuh','curious','beat',duration=1.1,accent=True);cue(0,'nara','tujuh','doubt',offset=.2,duration=1.1)
cam(1,'two');cam(1,'reaction',{'word':'harga','offset':-.18},focus='bima');shots[1]['actors']['nara']['expression']='curious';cue(1,'nara','Coba','curious','beat',duration=.7);cue(1,'bima','Dua','thinking','think',duration=2.7);cue(1,'bima','mana','doubt',duration=.7)
cam(2,'close',focus='pijar');cam(2,'detail',{'word':'seratus','offset':-.12});shots[2].update(prop='harga',display={'heading':'Harga awal','counterBase':100});shots[2]['actors']['pijar']['expression']='happy';cue(2,'pijar','Kita','happy','beat',duration=1.1)
cam(3,'two');cam(3,'detail',{'word':'separuh','offset':.05});cam(3,'reaction',{'word':'Terus','offset':-.12},focus='nara');shots[3].update(prop='harga',display={'heading':'Potongan pertama · 50%','counterBase':100});shots[3]['events']=[{'type':'remove','prop':'harga','from':100,'to':50,'at':{'word':'separuh','offset':.12},'duration':1.05,'label':'Potongan pertama'}];cue(3,'bima','Diskon','curious','point',target='harga',duration=.65);cue(3,'nara','Terus','understood',nod=True,duration=.8)
cam(4,'detail');shots[4].update(prop='harga',display={'heading':'Potongan kedua · dari Rp50.000','counterBase':50});shots[4]['events']=[{'type':'highlight','prop':'harga','count':10,'at':{'word':'sepuluh','offset':-.05},'duration':.7,'label':'20% dari harga yang tersisa'}];cue(4,'bima','sepuluh','surprised',duration=1.1,nod=True)
cam(5,'detail');cam(5,'reaction',2.00,focus='bima');shots[5].update(prop='harga',display={'heading':'Harga yang dibayar','counterBase':50});shots[5]['events']=[{'type':'remove','prop':'harga','from':50,'to':40,'at':{'word':'bayarnya','offset':-.15},'duration':.8,'label':'Potongan kedua'}];shots[5]['actors']['bima']['expression']='understood';cue(5,'bima','Oh','surprised',duration=.8);cue(5,'bima','empat','understood','beat',duration=1.15,nod=True)
cam(6,'close',focus='pijar');shots[6]['display']={'note':'Hemat Rp60.000 = 60%','notePlacement':'lower'};shots[6]['actors']['pijar']['expression']='happy';cue(6,'pijar','enam','understood','beat',duration=1.2,accent=True);cue(6,'bima','Betul','happy',nod=True)
cam(7,'reaction',focus='bima');shots[7]['actors']['bima']['expression']='disappointed';cue(7,'bima','menjumlahkan','understood','beat',duration=1.3);cue(7,'nara','diskonnya','happy',duration=1.1)
cam(8,'two');cam(8,'wide',{'word':'Yuk','offset':-.2},cast=['bima','nara','pijar'],framing={'portrait':{'position':[0,2.35,7],'target':[0,1.6,.7],'lens':38},'landscape':{'position':[0,2.85,8.3],'target':[0,2.1,.7],'lens':36},'square':{'position':[0,2.3,7.1],'target':[0,1.6,.7],'lens':40}});shots[8]['display']={'footer':'projectpintar.com'};shots[8]['actors']['nara']['expression']='happy';cue(8,'nara','Yuk','happy','wave',duration=1.3,lookAt='camera');cue(8,'bima','paham','understood',nod=True,duration=.9)
shots[8]['actors']['pijar']={'position':[0,1.35,.3],'expression':'happy','lookAt':'camera'}
hook=e['shots'][0]
assert hook['id']=='hook'
hook.update(optionalInRecipe=True,display={'note':'50% + 20% = 70%?','notePlacement':'lower'},actors={'bima':{'expression':'curious','lookAt':'camera'}},cameraPlan=[{'type':'close','focus':'bima','at':0,'transition':'cut','framing':{'landscape':{'lens':40}}}],acting=[{'actor':'bima','at':{'word':'Diskon'},'gesture':'beat','expression':'happy','duration':.85,'intensity':.65,'accent':True},{'actor':'bima','at':{'word':'berapa','offset':-.15},'expression':'curious','gesture':'beat','lookAt':'camera','duration':.85,'intensity':.7}])
e['hookRange']={'start':0,'duration':hook['duration']}
e['openingRange']={'start':0,'duration':round(e['shots'][2]['start']+e['shots'][2]['duration'],3)}
e['previewRange']={'start':shots[3]['start'],'duration':round(shots[5]['start']+shots[5]['duration']-shots[3]['start'],3)}
(root/'episodes/diskon.json').write_text(json.dumps(e,ensure_ascii=False,indent=2)+'\n')
print('Directed episode:',e['duration'],'sample:',e['previewRange'])
