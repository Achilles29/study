"""Validate review artifacts, readable exports, source synchronization and scoped progress."""
from pathlib import Path
from collections import Counter
from urllib.parse import unquote
import csv, hashlib, json, py_compile, re, subprocess
import language, science
from assets import decorate

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = ROOT / 'docs/kurikulum/kelas-05-sd/bank-soal'
BACKUP = Path('/root/backups/sd5-stage1-20261119')
subjects = {'matematika', 'bahasa-indonesia', 'ipas'}
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
rows_total = 0
materials = []
for csv_file in sorted(BASE.glob('*/*/impor.csv')):
    folder = csv_file.parent
    if folder.parent.name not in subjects:
        continue
    rows = list(csv.DictReader(csv_file.open(encoding='utf-8-sig')))
    assert len(rows) == 100
    assert Counter(row['kesulitan'] for row in rows) == {'mudah': 30, 'sedang': 30, 'sulit': 40}
    digest = sha(csv_file)
    assert (folder / 'impor.csv.sha256').read_text() == digest + '  impor.csv\n'
    for name, key in [('review.json', 'sha256_csv'), ('import-receipt.json', 'sha256_csv'), ('KURASI.json', 'csv_sha256')]:
        assert json.loads((folder / name).read_text())[key] == digest
    items = json.loads((folder / 'AUTHORING.json').read_text())
    by_prompt = {item['prompt']: item for item in items}
    assert len(by_prompt) == 100
    if folder.parent.name != 'matematika':
        module = language if folder.parent.name == 'bahasa-indonesia' else science
        rebuilt = decorate(module.build(int(folder.name[:2]))).items
        assert rebuilt == items, ('Authored source drift', folder)
    manuscript = (folder / 'SOAL-DAN-PEMBAHASAN.md').read_text()
    assert len(re.findall(r'^## \d+\. ', manuscript, re.M)) == 100
    assert len(re.findall(r'^\*\*Kunci: [ABCD]\.\*\* ', manuscript, re.M)) == 100
    def media(text):
        return re.sub(r'\[GAMBAR:\s*([^\]]+)\]', lambda m: '\n\n![Ilustrasi soal](gambar/' + m[1].strip() + ')\n\n', text)
    for number, row in enumerate(rows, 1):
        source = by_prompt[row['soal']]
        assert source['answer'] == row[row['kunci'].lower()] and source['explanation'] == row['bahasan']
        assert set(source['wrong']) == {row[k] for k in 'abcd' if k.upper() != row['kunci']}
        block = '\n'.join([f"## {number}. {row['kesulitan'].capitalize()}", '', media(row['soal']), ''] +
                          [f'{key.upper()}. {media(row[key])}' for key in 'abcd'] + ['', f"**Kunci: {row['kunci']}.** {row['bahasan']}", ''])
        assert block in manuscript, (folder, number, 'Readable export mismatch')
    materials.append({'folder': str(folder.relative_to(BASE)), 'sha256_csv': digest, 'rows': 100})
    rows_total += 100
assert len(materials) == 24 and rows_total == 2400

links = 0
for path in BASE.rglob('*.md'):
    for target in re.findall(r'!?\[[^\]\n]*\]\(([^)\n]+)\)', path.read_text()):
        if re.match(r'^(?:https?://|mailto:|#)', target):
            continue
        destination = unquote(target.split('#', 1)[0].strip('<>'))
        assert (path.parent / destination).exists(), (path, target)
        links += 1

read_csv = lambda path: list(csv.DictReader(path.open(encoding='utf-8-sig')))
before = read_csv(BACKUP / 'progres.csv')
after = read_csv(ROOT / 'docs/kurikulum/bank-soal-progres.csv')
assert len(before) == len(after)
changed = 0
for old, new in zip(before, after):
    if old != new:
        assert new['jalur'] == 'inti' and new['kelas'] == 'kelas-05-sd' and new['mapel'] in subjects
        assert dict(old, status='aktif') == new
        changed += 1
assert changed == 24
progress = (ROOT / 'docs/kurikulum/bank-soal-progres.md').read_text()
without_section = re.sub(r'<!-- sd5-stage1-20261120 -->.*?<!-- /sd5-stage1-20261120 -->', '', progress, flags=re.S)
assert without_section.rstrip() == (BACKUP / 'progres.md').read_text().rstrip()

python_files = list(HERE.glob('*.py'))
for path in python_files:
    py_compile.compile(str(path), doraise=True)
php_files = list(HERE.glob('*.php')) + [ROOT / 'scripts/import_reviewed_sd_material.php'] + [
    ROOT / 'application/controllers/cli' / filename for filename in
    ['Import_reviewed_sd_material.php', 'Revise_sd5_frequency.php', 'Revise_sd5_explanations.php']]
for path in php_files:
    result = subprocess.run(['php', '-l', str(path)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr

report = {'date': '2026-11-20', 'status': 'passed', 'materials': 24, 'questions': 2400,
          'raw_language_and_science_source_items_exact': 1600, 'readable_question_blocks_exact': 2400,
          'csv_review_receipt_and_curation_hash_matches': 24, 'local_markdown_links_valid': links,
          'only_authorized_progress_rows_changed': changed, 'prior_progress_document_preserved': True,
          'python_syntax_files': len(python_files), 'php_syntax_files': len(php_files),
          'limits': ['Berkas dan sintaks diperiksa; ini bukan bukti seluruh penafsiran soal benar atau uji seluruh antarmuka aplikasi.'],
          'errors': [], 'packages': materials}
(BASE / 'VERIFIKASI-BERKAS.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({k: v for k, v in report.items() if k not in ['packages', 'limits']}, ensure_ascii=False))
