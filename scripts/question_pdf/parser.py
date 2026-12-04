"""Numbered exam PDF importer. No network, OCR, answer guessing or PDF actions."""
import base64
import re
import fitz

NUMBER = re.compile(r'^(\d{1,3})[.)]\s*(.*)$')
OPTION = re.compile(r'^([A-Da-d])[.)]\s*(.*)$')


def spatial_order(lines):
    """Keep a separately rendered number before text on the same baseline."""
    groups = []
    for r, t in sorted(lines, key=lambda v: v[0].y0):
        if not groups or r.y0 - groups[-1][0][0].y0 > 2.5:
            groups.append([])
        groups[-1].append((r, t))
    return [line for group in groups for line in sorted(group, key=lambda v: v[0].x0)]


def section_kind(text):
    text = re.sub(r'^[A-Z][.)]\s*', '', text, flags=re.I)
    if re.fullmatch(r'Pilihan\s+Ganda|Multiple[ -]Choice', text, re.I):
        return 'choice'
    if re.fullmatch(r'Pilihan\s+Ganda\s+Kompleks(?:\s+dan\s+Benar[/ -]Salah)?|Benar[/ -]Salah', text, re.I):
        return 'complex'
    if re.fullmatch(r'Isian\s+Singkat|Short\s+Answers?', text, re.I):
        return 'short'
    if re.fullmatch(r'(?:Contoh\s+Jawaban\s+)?Uraian|Written\s+Responses?|Sample\s+Answers?', text, re.I):
        return 'essay'
    return None


def parse(data):
    doc = fitz.open(stream=data, filetype='pdf')
    if doc.needs_pass or not 1 <= len(doc) <= 100:
        raise ValueError('PDF harus tanpa sandi dan berisi 1–100 halaman.')
    result = {'format': 'PDF naskah', 'headings': [], 'errors': [], 'items': [], 'images': {}}
    mode = 'questions'
    kind = 'choice'
    explanations = {}
    explanation_number = None
    keys = {}
    essay_keys = {}
    answer_number = None
    total_pixels = 0
    for page_no, page in enumerate(doc):
        if page.rect.width > 2000 or page.rect.height > 2000:
            raise ValueError('Ukuran halaman PDF terlalu besar.')
        lines = []
        # Text lines keep x/y positions: options may be arranged A/B then C/D.
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                t = ''.join(s['text'] for s in line['spans']).strip()
                r = fitz.Rect(line['bbox'])
                if t and r.y0 > page.rect.height * .075 and r.y1 < page.rect.height * .94:
                    lines.append((r, t))
        lines = spatial_order(lines)
        if not lines:
            result['errors'].append(f'Halaman {page_no + 1}: teks tidak terbaca. PDF hasil pindai perlu OCR terlebih dahulu.')
            continue
        starts = []
        question_lines = []
        section_boundaries = []
        for r, t in lines:
            if re.fullmatch(r'(?:Kunci\s+Jawaban|Answer\s+Key)\s*:?', t, re.I):
                mode, kind, answer_number = 'keys', 'choice', None
                section_boundaries.append(r.y0)
                continue
            if re.match(r'^Pembahasan(?:\s|$)', t, re.I) and r.x0 < page.rect.width * .16:
                mode, explanation_number = 'explanations', None
                section_boundaries.append(r.y0)
                continue
            if mode == 'explanations' and re.match(r'^(?:Catatan\s+sumber|Daftar\s+pustaka|Referensi)\b', t, re.I):
                mode = 'notes'
                continue
            if mode == 'notes':
                continue
            new_kind = section_kind(t)
            if new_kind:
                kind, answer_number = new_kind, None
                section_boundaries.append(r.y0)
                continue
            if mode == 'explanations':
                m = NUMBER.match(t)
                if m and r.x0 < page.rect.width * .16:
                    explanation_number = int(m[1])
                    if explanation_number in explanations:
                        result['errors'].append(f'Pembahasan {explanation_number} berulang.')
                    explanations[explanation_number] = m[2]
                elif explanation_number is not None:
                    explanations[explanation_number] += ' ' + t
                continue
            if mode == 'keys':
                target = keys if kind == 'choice' else essay_keys
                # Multiple complete entries may share a text line. Preserve the
                # entire answer (including A dan B / every true-false statement).
                entry_pattern = r'(?<!\S)(\d{1,3})[.)]\s*' if kind == 'choice' else r'(?:^|(?<=  ))(\d{1,3})[.)]\s*'
                entries = list(re.finditer(entry_pattern, t))
                if entries:
                    for i, m in enumerate(entries):
                        n = int(m[1])
                        answer = t[m.end():entries[i + 1].start() if i + 1 < len(entries) else len(t)].strip()
                        if n in keys or n in essay_keys:
                            result['errors'].append(f'Kunci nomor {n} berulang.')
                        target[n] = answer
                        answer_number = n
                elif answer_number is not None:
                    if kind != 'choice' or (not target[answer_number] and re.fullmatch('[A-Da-d]', t)):
                        target[answer_number] += (' ' if target[answer_number] else '') + t
                continue
            question_lines.append((r, t))
            m = NUMBER.match(t)
            # Question starts sit in the left gutter; diagram labels do not.
            if m and r.x0 < page.rect.width * .16:
                starts.append((r, int(m[1]), m[2], kind))
        if not starts and mode != 'questions':
            continue
        if not starts:
            result['errors'].append(f'Halaman {page_no + 1}: nomor soal tidak dikenali. Gunakan susunan satu kolom seperti contoh.')
            continue
        drawings = [d['rect'] for d in page.get_drawings()]
        pictures = [fitz.Rect(i['bbox']) for i in page.get_image_info()]
        for idx, (start, number, initial, question_kind) in enumerate(starts):
            is_essay = question_kind != 'choice'
            bottom = starts[idx + 1][0].y0 - 1 if idx + 1 < len(starts) else page.rect.height * .93
            bottom = min([bottom] + [y - 1 for y in section_boundaries if y > start.y1])
            local_lines = [(r, t) for r, t in question_lines if start.y0 - 1 <= r.y0 < bottom]
            row = dict.fromkeys(['mapel','kelas','tingkat','kesulitan','soal','a','b','c','d','kunci','bahasan','gambar'], '')
            row['jenis'] = 'uraian' if is_essay else 'pilihan_ganda'
            row['soal'] = initial
            item = {'number': number, 'line': None, 'page': page_no + 1, 'row': row, 'errors': [], 'warnings': []}
            # Give each illustration its own option owner before merging vector
            # fragments. Adjacent A/B/C pictures must never become one A image.
            anchors = [(r, OPTION.match(t)[1].lower()) for r, t in local_lines
                       if not is_essay and OPTION.match(t)]
            def owner(rect):
                above = [(r, label) for r, label in anchors if r.y1 <= rect.y0 + 2]
                if not above:
                    return 'soal'
                latest = max(r.y0 for r, _ in above)
                columns = sorted([(r, label) for r, label in above if abs(r.y0 - latest) <= 3], key=lambda v: v[0].x0)
                for j, (r, label) in enumerate(columns):
                    right = columns[j + 1][0].x0 - 3 if j + 1 < len(columns) else page.rect.width
                    if r.x0 - 6 <= rect.x0 and rect.x1 <= right:
                        return label
                return 'soal'
            buckets = {}
            for r in drawings + pictures:
                if r.y0 >= start.y0 - 1 and r.y1 < bottom and r.width > 0 and r.height > 0:
                    if is_essay and r.height < 2 and r.width > 100:
                        continue
                    buckets.setdefault(owner(r), []).append(fitz.Rect(r))
            merged, owners = [], []
            for field, rectangles in buckets.items():
                bands = []
                for r in sorted(rectangles, key=lambda r: r.y0):
                    if bands and r.y0 <= bands[-1].y1 + 12:
                        bands[-1] |= r
                    else:
                        bands.append(r)
                merged.extend(bands)
                owners.extend([field] * len(bands))
            # Number/letter labels immediately below a figure belong to its crop.
            # Keep them spatially aligned instead of flattening 1/2/3/4 into prose.
            for figure_index, figure in enumerate(merged):
                original = fitz.Rect(figure)
                for label_rect, label in local_lines:
                    if (re.fullmatch(r'(?:[0-9]{1,3}|[A-Za-z])', label)
                            and original.y1 - 2 <= label_rect.y0 <= original.y1 + 6
                            and label_rect.y1 < bottom
                            and original.x0 - 6 <= label_rect.x0
                            and label_rect.x1 <= original.x1 + 6):
                        figure |= label_rect
                merged[figure_index] = figure
            events = []
            for r, t in local_lines:
                if NUMBER.match(t) and abs(r.x0 - start.x0) < 2 and abs(r.y0 - start.y0) < 2: continue
                if any((r & b).get_area() > r.get_area() * .5 for b in merged): continue
                events.append((r, t))
            markers = []
            for k, r in enumerate(merged):
                r = (r + (-3, -3, 3, 3)) & page.rect
                if r.width * r.height * 4 > 4000000: raise ValueError('Ilustrasi PDF terlalu besar.')
                pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=r, alpha=False)
                total_pixels += pix.width * pix.height
                if total_pixels > 64000000: raise ValueError('Total gambar melebihi 64 juta piksel. Bagi PDF menjadi beberapa berkas.')
                name = f'pdf-p{page_no + 1}-soal{number}-{k + 1}.png'
                result['images'][name] = base64.b64encode(pix.tobytes('png')).decode('ascii')
                markers.append((owners[k], r, f'[GAMBAR: {name}]'))
            # Prompt images stay in reading order; option images attach explicitly.
            events.extend((r, marker) for field, r, marker in markers if field == 'soal')
            prompt_markers = {marker for field, r, marker in markers if field == 'soal'}
            field = 'soal'
            # Track option columns so wrapped B/D text never attaches to A/C.
            option_columns = {}
            for r, t in spatial_order(events):
                x = r.x0
                if t in prompt_markers:
                    row['soal'] += ('\n' if row['soal'] else '') + t
                    continue
                m = OPTION.match(t) if not is_essay else None
                if m:
                    field = m[1].lower()
                    if row[field]: item['errors'].append(f'Pilihan {field.upper()} berulang.')
                    option_columns[round(x / 20)] = field
                    t = m[2]
                elif option_columns:
                    col = min(option_columns, key=lambda c: abs(c * 20 - x))
                    field = option_columns[col]
                row[field] += ('\n' if row[field] else '') + t
            for field, r, marker in markers:
                if field != 'soal':
                    row[field] += ('\n' if row[field] else '') + marker
            if question_kind == 'complex':
                if not re.search(r'benar\s+atau\s+salah', row['soal'], re.I):
                    row['soal'] += '\nTuliskan semua huruf jawaban yang benar (boleh lebih dari satu).'
                else:
                    row['soal'] += '\nTuliskan Benar atau Salah untuk setiap pernyataan A, B, dan seterusnya.'
                item['warnings'].append('Pilihan ganda kompleks / benar-salah diimpor sebagai jawaban tertulis (uraian), dinilai manual oleh pengelola. Semua pilihan dan kunci asli dipertahankan.')
            elif question_kind == 'short':
                row['soal'] += '\nTuliskan jawaban singkat.'
                item['warnings'].append('Isian singkat diimpor sebagai jawaban tertulis (uraian), dinilai manual oleh pengelola agar jawaban setara dapat diterima.')
            if not row['soal']: item['errors'].append('Teks soal tidak terbaca.')
            result['items'].append(item)
            if len(result['items']) > 500: raise ValueError('Maksimal 500 soal per impor.')
    seen = set()
    for item in result['items']:
        n, row = item['number'], item['row']
        if n in seen: item['errors'].append('Nomor soal berulang; gunakan nomor unik lintas bagian.')
        seen.add(n)
        row['bahasan'] = explanations.get(n, '').strip()
        if row['jenis'] == 'uraian':
            row['kunci'] = essay_keys.get(n, '')
            if not row['kunci']: item['errors'].append('Contoh jawaban uraian belum ditemukan pada bagian kunci.')
            item['warnings'].append('Uraian dinilai pengelola; contoh jawaban menjadi pedoman penilaian.')
        else:
            row['kunci'] = keys.get(n, '').upper()
            if not row['kunci']: item['errors'].append('Kunci A–D belum ditemukan; jawaban tidak ditebak.')
            if not all(row[k] for k in 'abc'): item['errors'].append('Pilihan A–C harus lengkap; D boleh dikosongkan.')
            if row['kunci'] and (row['kunci'] not in ('A', 'B', 'C', 'D') or not row[row['kunci'].lower()]):
                item['errors'].append('Kunci harus satu huruf yang merujuk pilihan tersedia; kunci kompleks tidak dipotong otomatis.')
    if not result['items']: result['errors'].append('Tidak ditemukan soal bernomor.')
    for n in set(keys) | set(essay_keys):
        if n not in seen: result['errors'].append(f'Kunci {n} tidak mempunyai soal yang terbaca.')
    for n in explanations:
        if n not in seen: result['errors'].append(f'Pembahasan {n} tidak mempunyai soal yang terbaca.')
    return result

if __name__ == '__main__':
    import json, sys
    with open(sys.argv[1], 'rb') as f: result = parse(f.read())
    print(json.dumps(result, ensure_ascii=False))
