#!/usr/bin/env python3
"""Export the Indonesian communication draft for review, not for import."""
import csv
import random
import re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
FOLDER=ROOT/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/02-berbicara-sopan-dan-bertanya-untuk-klarifikasi'
rows=[]
for level, count in [('mudah',30),('sedang',30),('sulit',40)]:
    lines=[line for line in (FOLDER/f'draf-{level}.md').read_text().splitlines() if re.match(r'^\d+\. ',line)]
    if len(lines)!=count: raise ValueError(f'{level}: {len(lines)} instead of {count}')
    for line in lines:
        first, b_separator, remaining = line.partition('; B. ')
        prefix, a_separator, a = first.rpartition(' A. ')
        question_match = re.fullmatch(r'\d+\. (.*)', prefix)
        match = re.fullmatch(r'(.*?); C\. (.*?); D\. (.*?)\s+\*\*Kunci ([ABCD])\.\*\* (.*)', remaining)
        if not b_separator or not a_separator or not question_match or not match: raise ValueError(f'Cannot parse: {line[:120]}')
        question=question_match.group(1)
        b,c,d,key,explanation=match.groups()
        options=[a,b,c,d];correct=options['ABCD'.index(key)]
        random.Random(20261110+len(rows)).shuffle(options)
        rows.append(['bahasa-indonesia','sd_2','advanced' if level=='sulit' else 'basic',question,*options,'ABCD'[options.index(correct)],explanation,'',level])
with (FOLDER/'draf.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan']);w.writerows(rows)
print(f'Exported {len(rows)} draft questions for review only.')
