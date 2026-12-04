#!/usr/bin/env python3
"""Structural and textual review aid for non-importable listening scripts."""
from pathlib import Path
from collections import Counter
import difflib
import re

BASE=Path(__file__).resolve().parents[1]/'docs/kurikulum/kelas-02-sd/bank-soal/bahasa-indonesia/01-menyimak-cerita-dan-menemukan-tokoh'
rows=[]
pattern=re.compile(r'^(\d+)\. \*\*Naskah:\*\* (.*?) \*\*Pertanyaan:\*\* (.*?) \*\*Pilihan:\*\* A\. (.*?); B\. (.*?); C\. (.*?); D\. (.*?)\. \*\*Kunci:\*\* ([ABCD])\. \*\*Pembahasan:\*\* (.+)$')
for level,count in [('mudah',30),('sedang',30),('sulit',40)]:
    lines=[line for line in (BASE/f'draf-{level}.md').read_text(encoding='utf8').splitlines() if re.match(r'^\d+\. ',line)]
    if len(lines)!=count:raise ValueError(f'{level}: {len(lines)} rows, expected {count}')
    for index,line in enumerate(lines,1):
        match=pattern.fullmatch(line)
        if not match:raise ValueError(f'{level} {index}: malformed row')
        number,story,question,a,b,c,d,key,explanation=match.groups()
        if int(number)!=index:raise ValueError(f'{level} {index}: wrong number')
        options=[a,b,c,d]
        if any(not value.strip() for value in [story,question,*options,explanation]) or len(set(v.casefold().strip() for v in options))!=4:
            raise ValueError(f'{level} {index}: blank field or repeated option')
        rows.append((level,index,story,question,options,key,explanation))
# Similarity is a triage aid; it cannot prove distinct meaning or correctness.
hits=[]
for i,row in enumerate(rows):
    for old in rows[:i]:
        score=difflib.SequenceMatcher(None,row[2].casefold(),old[2].casefold()).ratio()
        if score>=.75:hits.append((old[0],old[1],row[0],row[1],round(score,2)))
print('Counts:',dict(Counter(row[0] for row in rows)))
print('Story similarity >= 75%:',hits)
print('Draft only: audio, difficulty, keys, explanations and semantic overlap need review.')
