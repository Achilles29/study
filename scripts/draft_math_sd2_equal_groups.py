#!/usr/bin/env python3
"""Export the unreviewed equal-groups draft for structural checking only."""
import csv
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / 'docs/kurikulum/kelas-02-sd/bank-soal/matematika/03-perkalian-sebagai-kelompok-sama-banyak'

def short_rows(level):
    lines = (FOLDER / f'draf-{level}.md').read_text(encoding='utf-8').splitlines()
    for line in lines:
        if not re.match(r'^\d+\. ', line):
            continue
        question, rest = re.sub(r'^\d+\. ', '', line).split(' A. ', 1)
        match = re.fullmatch(r'(.*?); B\. (.*?); C\. (.*?); D\. (.*?)\. \*\*Kunci ([ABCD])\.\*\* (.*)', rest)
        if not match:
            raise ValueError(f'Cannot parse {level}: {line}')
        *options, key, explanation = match.groups()
        yield question, options, key, explanation

def hard_rows():
    text = (FOLDER / 'draf-sulit.md').read_text(encoding='utf-8')
    for part in re.split(r'(?m)^\d+\. ', text)[1:]:
        match = re.fullmatch(r'(.*?)\n\s*A\. (.*?)(?: {2,}|; )B\. (.*?)(?: {2,}|; )C\. (.*?)(?: {2,}|; )D\. (.*?)\n\s*Kunci: ([ABCD])\. (.*)\s*', part, re.S)
        if not match:
            raise ValueError(f'Cannot parse hard draft: {part[:100]}')
        question, a, b, c, d, key, explanation = match.groups()
        yield question.strip(), [a, b, c, d], key, explanation.strip()

def main():
    rows=[]
    for level, items in [('mudah', list(short_rows('mudah'))), ('sedang', list(short_rows('sedang'))), ('sulit', list(hard_rows()))]:
        expected=40 if level=='sulit' else 30
        if len(items)!=expected:
            raise ValueError(f'{level}: expected {expected}, found {len(items)}')
        for question, options, key, explanation in items:
            correct=options['ABCD'.index(key)]
            random.Random(20261109+len(rows)).shuffle(options)
            rows.append(['matematika','sd_2','advanced' if level=='sulit' else 'basic',question,*options,'ABCD'[options.index(correct)],explanation,'',level])
    with (FOLDER/'draf.csv').open('w',encoding='utf-8-sig',newline='') as file:
        writer=csv.writer(file)
        writer.writerow(['mapel','kelas','tingkat','soal','a','b','c','d','kunci','bahasan','gambar','kesulitan'])
        writer.writerows(rows)
    print(f'Exported {len(rows)} unreviewed questions; no import authorization created.')

if __name__=='__main__':
    main()
