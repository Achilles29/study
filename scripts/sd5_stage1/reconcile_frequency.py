"""Reconcile four controlled native revisions with their published source package."""
from pathlib import Path
import csv, hashlib, json, re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
plan = json.loads((HERE / 'FREQUENCY-REVISION-PLAN.json').read_text())
journal = json.loads((HERE / 'FREQUENCY-REVISION-RECEIPT.json').read_text())
assert journal['status'] == 'published_revisions'
assert journal['proposal_sha256'] == hashlib.sha256((HERE / 'FREQUENCY-REVISION-PLAN.json').read_bytes()).hexdigest()
assert len(journal['entries']) == len(plan['entries']) == 4
folder = ROOT / plan['folder']
csv_file = folder / 'impor.csv'
receipt_file = folder / 'import-receipt.json'
receipt = json.loads(receipt_file.read_text())
assert receipt['new'] == 100 and receipt['reused'] == 0
old_sha = hashlib.sha256(csv_file.read_bytes()).hexdigest()
assert old_sha == plan['old_csv_sha256'], 'Run reconciliation only once, against the original frozen CSV.'
with csv_file.open(encoding='utf-8-sig', newline='') as stream:
    reader = csv.DictReader(stream)
    headers = reader.fieldnames
    rows = list(reader)
items = json.loads((folder / 'AUTHORING.json').read_text())
origins = json.loads((folder / 'ASAL-BUTIR.json').read_text())
assert len(rows) == len(items) == len(origins) == 100
replacements = [
    ('P membuat 40 getaran', 'P membuat 400 getaran'),
    ('Q membuat 45 getaran', 'Q membuat 450 getaran'),
    ('P 20 per detik, Q 15 per detik', 'P 200 per detik, Q 150 per detik'),
    ('P 40 per detik, Q 45 per detik', 'P 400 per detik, Q 450 per detik'),
    ('keduanya 85 per detik', 'keduanya 850 per detik'),
    ('Q karena total getarannya 45', 'Q karena total getarannya 450'),
]
def revise(text):
    for old, new in replacements:
        text = text.replace(old, new)
    return text

for entry, published in zip(plan['entries'], journal['entries']):
    index = entry['number'] - 1
    assert rows[index] == entry['old_row']
    assert entry['id'] == published['question_id'] == receipt['question_ids'][index]
    assert entry['old_fingerprint'] == published['old_fingerprint'] == receipt['fingerprints'][index]
    assert published['old_version'] == 1 and published['new_version'] == 2 and published['readback_exact_match']
    source = next(it for it in items if it['prompt'] == entry['old_row']['soal'])
    source['prompt'] = revise(source['prompt'])
    source['answer'] = revise(source['answer'])
    source['wrong'] = [revise(option) for option in source['wrong']]
    source['explanation'] = entry['new_row']['bahasan']
    assert source['prompt'] == entry['new_row']['soal']
    assert source['answer'] == entry['new_row'][entry['new_row']['kunci'].lower()]
    assert set(source['wrong']) == {entry['new_row'][letter] for letter in 'abcd' if letter.upper() != entry['new_row']['kunci']}
    rows[index] = entry['new_row']
    receipt['fingerprints'][index] = published['new_fingerprint']
    origins[index]['published_revision'] = {'version': 2, 'record': 'REVISION-FREQUENCY.json'}

with csv_file.open('w', encoding='utf-8-sig', newline='') as stream:
    writer = csv.DictWriter(stream, fieldnames=headers)
    writer.writeheader()
    writer.writerows(rows)
digest = hashlib.sha256(csv_file.read_bytes()).hexdigest()
(folder / 'impor.csv.sha256').write_text(digest + '  impor.csv\n')
receipt.update(sha256_csv=digest, initial_sha256_csv=old_sha, revision_receipt='REVISION-FREQUENCY.json')
review = json.loads((folder / 'review.json').read_text())
review.update(sha256_csv=digest, revision_record='REVISION-FREQUENCY.json')
record = {**journal, 'date': '2026-11-20', 'reason': plan['reason'], 'initial_sha256_csv': old_sha,
          'final_sha256_csv': digest, 'changes': plan['entries']}
for name, value in [('AUTHORING.json', items), ('ASAL-BUTIR.json', origins),
                    ('import-receipt.json', receipt), ('review.json', review), ('REVISION-FREQUENCY.json', record)]:
    (folder / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

md = [f'# {folder.name.split("-", 1)[1].replace("-", " ").capitalize()} — kelas 5 SD', '']
def media(text):
    return re.sub(r'\[GAMBAR:\s*([^\]]+)\]', lambda match: '\n\n![Ilustrasi soal](gambar/' + match[1].strip() + ')\n\n', text)
for number, row in enumerate(rows, 1):
    md += [f"## {number}. {row['kesulitan'].capitalize()}", '', media(row['soal']), '']
    md += [f'{letter.upper()}. {media(row[letter])}' for letter in 'abcd']
    md += ['', f"**Kunci: {row['kunci']}.** {row['bahasan']}", '']
(folder / 'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(md))

raw = HERE / 'ipas-04.txt'
text = raw.read_text()
assert text.count('P membuat 40 getaran') == 1
text = revise(text)
original_why = plan['entries'][0]['old_row']['bahasan']
assert text.count(original_why) == 1
text = text.replace(original_why, plan['entries'][0]['new_row']['bahasan'])
raw.write_text(text)
print(json.dumps({'status': 'reconciled', 'questions': 4, 'sha256_csv': digest}))
