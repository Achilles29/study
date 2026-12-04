#!/usr/bin/env python3
"""Cross-check source narratives, recording hashes, shuffled options, and keys."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
ap=argparse.ArgumentParser();ap.add_argument('--stage',type=Path,required=True);ap.add_argument('--manifest',default='audio-manifest.json');ap.add_argument('--csv',default='draf.csv');args=ap.parse_args()
manifest=json.loads((FOLDER/args.manifest).read_text())['records']
rows=list(csv.DictReader((FOLDER/args.csv).open(encoding='utf-8-sig',newline='')))
i=0
for level,count in [('mudah',30),('sedang',30),('sulit',40)]:
    lines=[x for x in (FOLDER/f'draf-{level}.md').read_text().splitlines() if re.match(r'^\d+\. ',x)]
    assert len(lines)==count
    for number,line in enumerate(lines,1):
        head, sep, tail=line.partition(' **Pertanyaan:** ');assert sep
        story=head.split('**Naskah:** ',1)[1]
        question,sep,tail=tail.partition(' **Pilihan:** ');assert sep
        option_block,sep,tail=tail.partition(' **Kunci:** ');assert sep
        key,sep,explanation=tail.partition('. **Pembahasan:** ');assert sep and key in 'ABCD'
        matches=re.fullmatch(r'A\. (.*?); B\. (.*?); C\. (.*?); D\. (.*)',option_block);assert matches
        choices=list(matches.groups());record=manifest[i];row=rows[i]
        assert record['level']==level and record['number']==number
        assert record['story_sha256']==hashlib.sha256(story.encode('utf-8')).hexdigest()
        digest=record['audio_sha256'];asset=args.stage/(digest+'.mp3')
        assert asset.is_file() and hashlib.sha256(asset.read_bytes()).hexdigest()==digest
        assert row['soal']==question+'\n[SUARA:'+digest+']'
        assert sorted(row[x] for x in 'abcd')==sorted(choices)
        assert row[row['kunci'].lower()]==choices['ABCD'.index(key)]
        assert row['bahasan']==explanation and row['kesulitan']==level
        i+=1
assert i==len(rows)==len(manifest)==100
print('100 naskah, sidik jari rekaman, soal, pilihan, kunci, dan pembahasan cocok.')
