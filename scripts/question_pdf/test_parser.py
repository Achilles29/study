import base64, pathlib, unittest
import fitz
from parser import parse

SOURCE = pathlib.Path(__file__).resolve().parents[2] / 'docs/source/MTK.pdf'

class PdfTests(unittest.TestCase):
    def test_source(self):
        result = parse(SOURCE.read_bytes())
        self.assertEqual(len(result['items']), 32)
        self.assertEqual(len(result['images']), 5)
        self.assertFalse(result['errors'])
        self.assertFalse(any(q['errors'] for q in result['items']))
        self.assertEqual(''.join(q['row']['kunci'] for q in result['items'][:30]), 'BC DADABCCBDACBADABCD BDACBDACDB'.replace(' ', ''))
        self.assertTrue(all(q['row']['jenis'] == 'uraian' for q in result['items'][30:]))
        self.assertIn('8 stiker', result['items'][30]['row']['kunci'])
        self.assertEqual(result['items'][0]['row']['a'], 'Lingkaran')
        for data in result['images'].values():
            self.assertTrue(base64.b64decode(data).startswith(b'\x89PNG'))

    def test_english_source(self):
        result = parse(SOURCE.with_name('Inggris.pdf').read_bytes())
        self.assertEqual(len(result['items']), 32)
        self.assertEqual([q['number'] for q in result['items']], list(range(1, 33)))
        self.assertEqual(len(result['images']), 5)
        self.assertFalse(result['errors'])
        self.assertFalse(any(q['errors'] for q in result['items']))
        expected = 'C A D B C D B A D B C D C A B D C B A D C C A B D C D B C A'.split()
        self.assertEqual([q['row']['kunci'] for q in result['items'][:30]], expected)
        self.assertTrue(all(q['row']['jenis'] == 'pilihan_ganda' for q in result['items'][:30]))
        self.assertTrue(all(q['row']['jenis'] == 'uraian' for q in result['items'][30:]))
        self.assertEqual(result['items'][30]['row']['kunci'],
                         'She takes a raincoat. It keeps her dry. Accept equivalent sentences.')
        self.assertEqual(result['items'][31]['row']['kunci'],
                         'C, B, A. First, I put the first slice of bread on a plate. Accept equivalent sentences.')
        for number in (11, 25):
            prompt = result['items'][number-1]['row']['soal']
            self.assertNotIn('\n1\n2\n3\n4', prompt)
            name = next(n for n in result['images'] if f'-soal{number}-' in n)
            pix = fitz.Pixmap(base64.b64decode(result['images'][name]))
            self.assertGreaterEqual(pix.height, 90 if number == 11 else 120)

    def test_english_missing_keys_are_not_guessed(self):
        doc = fitz.open(SOURCE.with_name('Inggris.pdf')); doc.delete_page(7)
        result = parse(doc.tobytes())
        self.assertEqual(len(result['items']), 32)
        self.assertTrue(all(q['errors'] for q in result['items']))
        self.assertTrue(all(not q['row']['kunci'] for q in result['items']))

    def test_missing_keys_block_every_question(self):
        doc = fitz.open(SOURCE); doc.delete_page(7)
        result = parse(doc.tobytes())
        self.assertEqual(len(result['items']), 32)
        self.assertTrue(all(q['errors'] for q in result['items']))
        self.assertTrue(all(not q['row']['kunci'] for q in result['items']))

    def test_pancasila_source(self):
        source = next(SOURCE.parent.glob('Pendidikan Pancasila*.pdf'))
        result = parse(source.read_bytes())
        self.assertFalse(result['errors'])
        self.assertEqual([q['number'] for q in result['items']], list(range(1, 41)))
        self.assertFalse(any(q['errors'] for q in result['items']))
        rows = [q['row'] for q in result['items']]
        self.assertEqual([q['kunci'] for q in rows[:20]],
                         'C B B C B A A B C A A C B B C C B C A C'.split())
        self.assertTrue(all(q['jenis'] == 'pilihan_ganda' and q['d'] == '' for q in rows[:20]))
        self.assertTrue(all(q['jenis'] == 'uraian' and not any(q[k] for k in 'abcd') for q in rows[20:]))
        self.assertEqual([q['kunci'] for q in rows[20:25]],
                         ['A dan B', 'A dan C', 'A dan B', 'A Benar; B Salah; C Benar.', 'A Salah; B Benar; C Benar.'])
        self.assertEqual(rows[25]['kunci'], 'tanah air / Indonesia')
        self.assertEqual(rows[35]['kunci'], 'Lima sila.')
        self.assertTrue(all(q['bahasan'].startswith('Jawaban: ') and len(q['bahasan']) > 70 for q in rows))
        self.assertNotIn('Catatan sumber', rows[39]['bahasan'])
        self.assertNotIn('Rujukan tambahan', rows[39]['bahasan'])
        self.assertTrue(all(any('dinilai manual' in w for w in q['warnings']) for q in result['items'][20:35]))
        self.assertIn('lebih dari satu', rows[20]['soal'])
        self.assertIn('B. pergi ke tempat ibadah', rows[20]['soal'])
        self.assertIn('dari sepeda', rows[19]['c'])
        self.assertNotIn('dari sepeda', rows[19]['b'])
        # 17 original pictures plus two preserved true/false tables.
        self.assertEqual(len(result['images']), 19)
        for n in (10, 14, 16, 18, 20):
            self.assertNotIn('[GAMBAR:', rows[n-1]['soal'])
            for i, field in enumerate('abc', 1):
                self.assertIn(f'-soal{n}-{i}.png]', rows[n-1][field])
        for n in (24, 25, 33, 39):
            self.assertIn(f'-soal{n}-1.png]', rows[n-1]['soal'])

    def test_pancasila_explanations_are_not_used_to_guess_missing_keys(self):
        doc = fitz.open(next(SOURCE.parent.glob('Pendidikan Pancasila*.pdf')))
        doc.delete_page(9)
        result = parse(doc.tobytes())
        self.assertEqual(len(result['items']), 40)
        self.assertTrue(all(q['errors'] and not q['row']['kunci'] for q in result['items']))
        self.assertTrue(all(q['row']['bahasan'] for q in result['items']))

    def test_actual_duplicate_keys_still_rejected(self):
        doc = fitz.open(SOURCE)
        page = doc[7]; page.wrap_contents()
        page.insert_text((45, 760), '31. Jawaban lain.')
        result = parse(doc.tobytes())
        self.assertIn('Kunci nomor 31 berulang.', result['errors'])

    def test_choice_key_must_reference_existing_option_and_not_drop_multiple_answers(self):
        for key in ('D', 'A dan B'):
            doc = fitz.open(); p = doc.new_page()
            for y, t in [(100, '1. Pilih jawaban.'), (130, 'A. Satu'), (160, 'B. Dua'), (190, 'C. Tiga')]:
                p.insert_text((45, y), t)
            p = doc.new_page(); p.insert_text((45, 100), 'Kunci Jawaban'); p.insert_text((45, 130), '1. ' + key)
            result = parse(doc.tobytes())
            self.assertTrue(result['items'][0]['errors'])
            self.assertEqual(result['items'][0]['row']['kunci'], key.upper())

    def test_scan_is_not_silently_empty(self):
        source = fitz.open(SOURCE); doc = fitz.open(); p=doc.new_page()
        p.insert_image(p.rect, stream=source[0].get_pixmap().tobytes('png'))
        result = parse(doc.tobytes())
        self.assertFalse(result['items']); self.assertTrue(result['errors'])

    def test_encrypted_rejected(self):
        doc=fitz.open(SOURCE)
        with self.assertRaises(ValueError):
            parse(doc.tobytes(encryption=fitz.PDF_ENCRYPT_AES_256, owner_pw='owner', user_pw='secret'))

    def test_tiny_raster_and_two_column_options(self):
        doc=fitz.open();p=doc.new_page()
        p.insert_text((45,110),'1. Lihat gambar kecil berikut.')
        pix=fitz.Pixmap(fitz.csRGB,fitz.IRect(0,0,1,1));pix.clear_with(0)
        p.insert_image(fitz.Rect(75,130,76,131),stream=pix.tobytes('png'))
        for x,y,t in [(70,160,'A. Satu'),(310,160,'B. Dua'),(70,185,'C. Tiga'),(310,185,'D. Empat')]:p.insert_text((x,y),t)
        p=doc.new_page();p.insert_text((45,110),'Kunci Jawaban');p.insert_text((45,140),'1. B')
        result=parse(doc.tobytes());self.assertFalse(result['errors']);self.assertEqual(len(result['images']),1)
        self.assertEqual(result['items'][0]['row']['b'],'Dua');self.assertEqual(result['items'][0]['row']['kunci'],'B')

if __name__=='__main__': unittest.main()
