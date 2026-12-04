"""Export individually authored Grade 2 items; this helper does not generate questions or certify semantic review."""
from pathlib import Path
import csv,json,hashlib,re,random,unicodedata
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
HEADERS=['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']

def parse_source(path):
    items=[]
    for n,line in enumerate(Path(path).read_text().splitlines(),1):
        if not line.strip() or line.startswith('#'):continue
        fields=line.split('|')
        if len(fields)!=7:raise ValueError((n,'Expected difficulty,prompt,answer,3distractors,explanation',len(fields)))
        difficulty,prompt,answer,b,c,d,explanation=[unicodedata.normalize('NFC',x.strip()) for x in fields]
        assert difficulty in ('mudah','sedang','sulit'),(n,difficulty)
        assert len({answer,b,c,d})==4 and all([prompt,answer,b,c,d,explanation]),n
        items.append(dict(difficulty=difficulty,prompt=prompt,answer=answer,wrong=[b,c,d],explanation=explanation))
    return items

def export(folder,subject,items):
    p=Path(folder);p=ROOT/p if not p.is_absolute() else p
    assert p.is_relative_to(ROOT/'docs/kurikulum') and 'kelas-02-sd' in p.parts
    assert len(items)==100 and Counter(i['difficulty']for i in items)=={'mudah':30,'sedang':30,'sulit':40}
    assert len({' '.join(i['prompt'].casefold().split())for i in items})==100
    assert not(p/'import-receipt.json').exists(),'Published packages are frozen'
    p.mkdir(parents=True,exist_ok=True);rows=[];manuscript=[];images=set()
    seed=int.from_bytes(hashlib.sha256(str(p.relative_to(ROOT)).encode()).digest()[:8],'big'); rng=random.Random(seed)
    slots=list(range(4))*25;rng.shuffle(slots)
    def mdmedia(text):
        return re.sub(r'\[GAMBAR: ([A-Za-z0-9_.-]+)\]',r'\n\n![Ilustrasi soal](gambar/\1)\n\n',text)
    for n,item in enumerate(items,1):
        choices=item['wrong'].copy();rng.shuffle(choices);choices.insert(slots[n-1],item['answer'])
        refs=list(dict.fromkeys(re.findall(r'\[GAMBAR: ([A-Za-z0-9_.-]+)\]',' '.join([item['prompt']]+choices))))
        images.update(refs)
        row=dict(zip(HEADERS,[subject,'sd_2','advanced'if item['difficulty']=='sulit'else'basic',item['prompt'],*choices,'ABCD'[slots[n-1]],item['explanation'],'|'.join(refs),item['difficulty']]))
        rows.append(row)
        manuscript += [f"## {n}. {item['difficulty'].capitalize()}",'',mdmedia(item['prompt']),'']
        for k,v in zip('ABCD',choices):manuscript.append(f'{k}. {mdmedia(v)}')
        manuscript += ['',f"**Kunci: {row['kunci']}.** {item['explanation']}",'']
    with(p/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:w=csv.DictWriter(f,fieldnames=HEADERS);w.writeheader();w.writerows(rows)
    (p/'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(manuscript))
    manifest={name:hashlib.sha256((p/'gambar'/name).read_bytes()).hexdigest()for name in sorted(images)}
    digest=hashlib.sha256((p/'impor.csv').read_bytes()).hexdigest()
    # Export preserves actual review claims only when the reviewed CSV is unchanged.
    review_path=p/'review.json';old=json.loads(review_path.read_text()) if review_path.exists()else{}
    review=old if old.get('sha256_csv')==digest else {'status':'draf_kurasi','checks':{'rows':100,'difficulty':dict(Counter(i['difficulty']for i in items)),'semantic_review_completed':False}}
    review.update(sha256_csv=digest,sha256_images=manifest)
    review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
    (p/'impor.csv.sha256').write_text(digest+'  impor.csv\n')
    print(json.dumps({'folder':str(p.relative_to(ROOT)),'rows':100,'images':len(images),'sha256_csv':digest,'review_status':review['status']},ensure_ascii=False))
    return p
