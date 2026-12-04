"""Stage 280 individually written replacements; leave published files unchanged."""
from pathlib import Path
from collections import Counter
import csv, hashlib, json, random, shutil, subprocess

ROOT=Path(__file__).resolve().parents[2]
base=ROOT/'docs/kurikulum/kelas-01-sd/bank-soal/pjok'
work=Path('/tmp/sd1-pjok-hard-review')
backup=Path('/root/backups/sd14-reconcile-20261117/before-pjok-hard-review')
snapshot=json.loads(Path('/tmp/sd1-pjok-before-hard-review.json').read_text())
db={int(q['id']):q for q in snapshot['questions']}
sha=lambda b:hashlib.sha256(b).hexdigest()
plan={'date':'2026-11-17','review_complete':True,'materials':[]}
for number in range(2,9):
    folder=next(base.glob(f'{number:02d}-*'))
    receipt=json.loads((folder/'import-receipt.json').read_text())
    assert not receipt.get('hard_revision'), 'Already revised: published package is frozen'
    review=json.loads((folder/'review.json').read_text())
    assert sha((folder/'impor.csv').read_bytes())==receipt['sha256_csv']==review['sha256_csv']
    rows=list(csv.DictReader((folder/'impor.csv').open(encoding='utf-8-sig')))
    assert len(rows)==100
    source=ROOT/f'scripts/sd1_pjok_review/{number:02d}-sulit.txt'
    lines=source.read_text().splitlines()
    assert len(lines)==40 and len(set(lines))==40
    rng=random.Random(f'pjok-sd1-hard-review-{number}')
    positions=list(range(4))*10;rng.shuffle(positions)
    revised=[];whys=[];stems=[]
    for offset,line in enumerate(lines):
        prompt,answer,b,c,d,why=line.split('|')
        old=rows[60+offset].copy();q=db[int(receipt['question_ids'][60+offset])]
        assert q['fingerprint']==receipt['fingerprints'][60+offset]
        assert q['status']=='published' and q['question_difficulty']=='hard'
        assert old['kesulitan']=='sulit' and old['mapel']=='penjaskes'
        names=old['gambar'].split('|')if old['gambar']else[]
        if '[GAMBAR]'in prompt:
            assert len(names)==1
            prompt=prompt.replace('[GAMBAR]','[GAMBAR: '+names[0]+']\n')
        else:
            assert not names, (number,offset+61,'Existing figure must stay relevant')
        assert len({answer,b,c,d})==4 and len(why)>=25
        wrong=[b,c,d];rng.shuffle(wrong);position=positions[offset];wrong.insert(position,answer)
        row=old.copy();row.update(soal=prompt,bahasan=why,kunci='ABCD'[position],**dict(zip('abcd',wrong)))
        rows[60+offset]=row;stems.append(prompt);whys.append(why)
        revised.append({'number':61+offset,'question_id':int(q['id']),
                        'old_version':int(q['content_version']),'old_fingerprint':q['fingerprint'],
                        'old_row':old,'new_row':row})
    assert len(set(stems))==len(set(whys))==40
    target=work/folder.name;target.mkdir(parents=True,exist_ok=True)
    shutil.copytree(folder/'gambar',target/'gambar',dirs_exist_ok=True)
    with(target/'impor.csv').open('w',encoding='utf-8-sig',newline='')as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
    assert Counter(r['kesulitan']for r in rows)=={'mudah':30,'sedang':30,'sulit':40}
    audit=subprocess.run(['python3',str(ROOT/'scripts/audit_bank_material.py'),str(target/'impor.csv'),
                          '--mapel','penjaskes','--kelas','sd_1'],capture_output=True,text=True)
    assert audit.returncode==0,audit.stdout+audit.stderr
    saved=backup/folder.name;saved.mkdir(parents=True,exist_ok=True)
    for name in ['impor.csv','impor.csv.sha256','review.json','import-receipt.json','SOAL-DAN-PEMBAHASAN.md','README.md']:
        if not(saved/name).exists():shutil.copyfile(folder/name,saved/name)
    plan['materials'].append({'folder':folder.name,'old_sha256_csv':receipt['sha256_csv'],
                             'new_sha256_csv':sha((target/'impor.csv').read_bytes()),
                             'source_sha256':sha(source.read_bytes()),'replacements':revised})
work.mkdir(exist_ok=True)
proposal=work/'proposal.json';proposal.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n')
proposal.chmod(0o600)
print('Staged: 7 materials, 280 new hard questions; published CSVs untouched.')
