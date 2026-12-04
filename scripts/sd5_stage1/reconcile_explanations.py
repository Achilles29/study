"""Reconcile published explanation-only native edits without reimporting any IDs."""
from pathlib import Path
from collections import defaultdict
import csv, hashlib, json, re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
plan_file = HERE / 'EXPLANATION-REVISION-PLAN.json'
plan = json.loads(plan_file.read_text())
journal = json.loads((HERE / 'EXPLANATION-REVISION-RECEIPT.json').read_text())
assert journal['status'] == 'published_revisions'
assert journal['proposal_sha256'] == hashlib.sha256(plan_file.read_bytes()).hexdigest()
assert len(journal['entries']) == len(plan['entries']) == 115
by_id = {entry['question_id']: entry for entry in journal['entries']}
folders = defaultdict(list)
for entry in plan['entries']:
    published = by_id[entry['id']]
    assert entry['old_version'] == published['old_version'] == 1
    assert published['new_version'] == 2 and published['readback_exact_match']
    assert entry['old_fingerprint'] == published['fingerprint']
    folders[entry['folder']].append(entry)

for relative, entries in folders.items():
    folder = ROOT / relative
    original = (folder / 'impor.csv').read_bytes()
    old_sha = hashlib.sha256(original).hexdigest()
    assert old_sha == plan['csv_sha256'][relative], 'Reconcile once against the approved original.'
    with (folder / 'impor.csv').open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames
        rows = list(reader)
    items = json.loads((folder / 'AUTHORING.json').read_text())
    origins = json.loads((folder / 'ASAL-BUTIR.json').read_text())
    receipt = json.loads((folder / 'import-receipt.json').read_text())
    raw_file = HERE / (('bahasa' if folder.parent.name == 'bahasa-indonesia' else 'ipas') + '-' + folder.name[:2] + '.txt')
    raw_lines = raw_file.read_text().splitlines()
    for entry in entries:
        index = entry['number'] - 1
        assert rows[index] == entry['old_row']
        assert receipt['question_ids'][index] == entry['id']
        assert receipt['fingerprints'][index] == entry['old_fingerprint']
        source = next(it for it in items if it['prompt'] == entry['old_row']['soal'])
        assert source['explanation'] == entry['old_row']['bahasan']
        line_index = source['source']['line'] - 1
        parts = raw_lines[line_index].split('|')
        assert len(parts) == 7 and parts[-1] == entry['old_row']['bahasan']
        parts[-1] = source['explanation'] = entry['new_row']['bahasan']
        raw_lines[line_index] = '|'.join(parts)
        rows[index] = entry['new_row']
        origins[index]['published_revision'] = {'version': 2, 'record': 'REVISION-EXPLANATIONS.json'}
    with (folder / 'impor.csv').open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    digest = hashlib.sha256((folder / 'impor.csv').read_bytes()).hexdigest()
    review = json.loads((folder / 'review.json').read_text())
    review.update(sha256_csv=digest, explanation_revision_record='REVISION-EXPLANATIONS.json')
    receipt.update(sha256_csv=digest, initial_sha256_csv=old_sha, explanation_revision_receipt='REVISION-EXPLANATIONS.json')
    record = {'date': '2026-11-20', 'status': 'published_revisions', 'reason': plan['reason'],
              'initial_sha256_csv': old_sha, 'final_sha256_csv': digest,
              'proposal_sha256': journal['proposal_sha256'], 'explanation_only': True,
              'entries': [by_id[e['id']] for e in entries], 'changes': entries}
    for name, value in [('AUTHORING.json', items), ('ASAL-BUTIR.json', origins),
                        ('review.json', review), ('import-receipt.json', receipt), ('REVISION-EXPLANATIONS.json', record)]:
        (folder / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    (folder / 'impor.csv.sha256').write_text(digest + '  impor.csv\n')
    raw_file.write_text('\n'.join(raw_lines) + '\n')
    md = [f'# {folder.name.split("-", 1)[1].replace("-", " ").capitalize()} — kelas 5 SD', '']
    def media(text):
        return re.sub(r'\[GAMBAR:\s*([^\]]+)\]', lambda match: '\n\n![Ilustrasi soal](gambar/' + match[1].strip() + ')\n\n', text)
    for number, row in enumerate(rows, 1):
        md += [f"## {number}. {row['kesulitan'].capitalize()}", '', media(row['soal']), '']
        md += [f'{letter.upper()}. {media(row[letter])}' for letter in 'abcd']
        md += ['', f"**Kunci: {row['kunci']}.** {row['bahasan']}", '']
    (folder / 'SOAL-DAN-PEMBAHASAN.md').write_text('\n'.join(md))
print(json.dumps({'status': 'reconciled', 'questions': 115, 'materials': len(folders)}))
