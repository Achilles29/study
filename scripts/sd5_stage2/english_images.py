"""Original vector diagrams rendered to PNG; labels are also provided in the question text."""
from pathlib import Path
import html
from PIL import Image,ImageDraw,ImageFont
HERE=Path(__file__).resolve().parent
OUT=HERE/'images'
CARDS={
 1:('Maya’s school morning','morning-sequence.png',[('6.00','Get up'),('6.30','Breakfast'),('7.00','Leave home'),('7.30','Lessons begin')],1),
 2:('Three cottages','cottage-clues.png',[('A','Small / white / red roof'),('B','Large / white / brown roof'),('C','Small / yellow / brown roof')],4),
 3:('Visiting the museum','museum-arrows.png',[('Entrance','Collect a visitor card'),('Blue arrows','Go to Room Two'),('Green arrows','Go to the exit'),('Exit','Return your card')],5),
 4:('A poster project last week','poster-roles.png',[('Dita','Drew the pictures'),('Writer','Wrote the captions'),('Eko','Checked the spelling')],9),
 5:('Friday display — planned jobs','display-plan.png',[('Ali','Hang pictures'),('Bela','Write labels'),('Caca','Check spelling'),('Doni','Guide visitors')],4),
 6:('River bus route','river-route.png',[('East Pier','Route end'),('Market Pier','Intermediate stop'),('Hill Pier','Route end')],2),
 7:('Two school bags','bag-comparison.png',[('Bag A','Blue / two pockets'),('Both','Strong straps'),('Bag B','Green / three pockets')],6),
 8:('Group poster — offers and plans','poster-plan.png',[('Nita','Draw the pictures'),('Omar','Write the captions'),('Pia','Check ready captions'),('Still undecided','The title')],1),
}
def make():
 OUT.mkdir(exist_ok=True)
 for n,(title,name,cards,case)in CARDS.items():
  count=len(cards);width=360*count+40
  svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="280" viewBox="0 0 {width} 280">',
   f'<rect width="{width}" height="280" fill="#f2f7fc"/>',
   f'<text x="30" y="42" font-family="DejaVu Sans" font-size="28" fill="#173650">{html.escape(title)}</text>']
  for i,(label,text)in enumerate(cards):
   x=25+360*i
   svg+=[f'<rect x="{x}" y="75" width="335" height="150" rx="14" fill="white" stroke="#789ab6" stroke-width="2"/>',
       f'<text x="{x+18}" y="115" font-family="DejaVu Sans" font-size="24" font-weight="bold" fill="#205878">{html.escape(label)}</text>']
   parts=text.split(' / ')if ' / 'in text else [text]
   for j,part in enumerate(parts):
    svg.append(f'<text x="{x+18}" y="{150+28*j}" font-family="DejaVu Sans" font-size="19" fill="#173650">{html.escape(part)}</text>')
  svg+=['<text x="30" y="260" font-family="DejaVu Sans" font-size="16" fill="#466278">Project Pintar — read together with the passage.</text>','</svg>']
  source=''.join(svg);(OUT/Path(name).with_suffix('.svg')).write_text(source)
  im=Image.new('RGB',(width,280),'#f2f7fc');draw=ImageDraw.Draw(im)
  font=lambda size:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',size)
  draw.text((30,12),title,font=font(28),fill='#173650')
  for i,(label,text)in enumerate(cards):
   x=25+360*i;draw.rounded_rectangle((x,75,x+335,225),radius=14,fill='white',outline='#789ab6',width=2)
   draw.text((x+18,90),label,font=font(24),fill='#205878')
   parts=text.split(' / ')if ' / 'in text else[text]
   for j,part in enumerate(parts):draw.text((x+18,130+28*j),part,font=font(19),fill='#173650')
  draw.text((30,240),'Project Pintar — read together with the passage.',font=font(16),fill='#466278')
  im.save(OUT/name)
def decorate(n,items):
 _,name,_,case=CARDS[n]
 target=next(q for q in items if q['source']['case']==case and q['difficulty']=='sulit')
 target['prompt']+='\n[GAMBAR: '+name+']'
 target['new_images']={name:str(OUT/name)}
