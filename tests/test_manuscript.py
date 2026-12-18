from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from scripts.manuscript import audit, numbers, W
from scripts.word_fonts import format_copy


class ManuscriptTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def put(self, name, content):
        path = self.root/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding='utf-8')
        return path

    def test_ranges(self):
        f = self.put('article.md', '材料[1–3,9]，图注［3］。\n## 参考文献\n[1] A\n[2] B\n[3] C\n[9] D')
        r = audit(f)
        self.assertEqual((r['occurrences'], r['unique'], r['first_use']), (5, 4, [1,2,3,9]))
        self.assertTrue(r['warnings'])
        self.assertTrue(audit(f, True)['errors'])
        for n in ['0', '3-2', '1,,3', '1–99999999']:
            with self.assertRaises(ValueError):
                list(numbers(n))

    def test_placeholders_fail_submission(self):
        f = self.put('article.md', '监测记录（2024）'+'[FL-05]'*5)
        self.assertEqual(audit(f)['unique'], 0)
        self.assertTrue(audit(f, True)['errors'])

    def test_order_missing_duplicate(self):
        f = self.put('article.md', '正文[2,1]。\n参考文献\n[2] A\n[2] B')
        r = audit(f, True)
        self.assertEqual(len(r['errors']), 3)
        self.assertIn('duplicate', r['errors'][0])
        self.assertIn('without', r['errors'][1])

    def test_scope(self):
        self.assertTrue(audit(self.root)['uncovered'])
        f = self.put('chapters/06_结论.md', '已有证据[1]。')
        self.put('chapters/07_参考文献.md', '[1] 参考条目')
        self.put('refs/evidence-map.md', 'Claim A links to source 1, p. 3.')
        self.put('plan/notes.md', 'TODO')
        self.assertFalse(audit(self.root, True)['errors'])
        f.rename(self.root/'chapters/06_试验结果.md')
        self.assertEqual(len(audit(self.root)['errors']), 4)
        self.put('plan/chapter-architecture.md', '- chapters/06_试验结果.md | role=review\n- chapters/07_参考文献.md | role=references')
        self.assertFalse(audit(self.root, True)['errors'])
        self.put('chapters/unexpected.md','Orphan')
        with self.assertRaises(ValueError):
            audit(self.root)

    def test_delivery_data_and_citation_locations(self):
        self.put('chapters/01_试验结果.md', '# 研究背景[1]\n结果[1]\n## 参考文献\n[1] Sample')
        self.put('refs/evidence-map.md', 'See p. 3')
        self.put('plan/experiment-protocol.md', 'Samples')
        self.put('plan/review/method-experiment-traceability.md', 'Paper A, p. 3')
        self.put('tables/table-schema.md', 'Load in N')
        self.put('figures/data-manifest.md', 'mock_load.csv')
        self.put('plan/notes.md', 'TODO')
        report = audit(self.root, True)
        self.assertEqual(len(report['errors']), 1)
        self.assertIn('planning data', report['errors'][0])
        self.assertEqual(report['citation_locations'][1], ['01_试验结果.md:1','01_试验结果.md:2'])
        self.put('figures/data-manifest.md', 'test-load.csv')
        self.assertFalse(audit(self.root, True)['errors'])

    def test_word_copy_and_fields(self):
        doc = self.root/'参考文献顺排稿.docx'
        xml = f'''<w:document xmlns:w="{W[1:-1]}"><w:body>
        <w:p><w:r><w:rPr><w:rFonts w:asciiTheme="majorHAnsi"/><w:b/></w:rPr>
        <w:t>试验 A</w:t></w:r><w:r><w:fldChar w:fldCharType="begin"/></w:r>
        <w:r><w:instrText> REF anchor </w:instrText></w:r>
        <w:r><w:fldChar w:fldCharType="separate"/></w:r>
        <w:r><w:t>[1]</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
        <w:tbl><w:tr><w:tc><w:p><w:r><w:t>表注[</w:t></w:r><w:r><w:t>1]</w:t></w:r></w:p></w:tc></w:tr></w:tbl>
        <w:p><w:r><w:t>参考文献</w:t></w:r></w:p>
        <w:p><w:r><w:t>[1] A</w:t></w:r></w:p></w:body></w:document>'''
        with ZipFile(doc, 'w') as src:
            src.writestr('word/document.xml', xml)
            src.writestr('word/comments.xml', b'preserved')
        original = doc.read_bytes()
        dest = self.root/'b.docx'
        self.assertEqual(format_copy(doc, dest), (5, 1))
        self.assertEqual(doc.read_bytes(), original)
        with self.assertRaises(FileExistsError):
            format_copy(doc, dest)
        with ZipFile(dest) as copy:
            root = ET.fromstring(copy.read('word/document.xml'))
            fonts = root.find('.//'+W+'rFonts')
            self.assertEqual(fonts.get(W+'eastAsia'), '宋体')
            self.assertEqual(fonts.get(W+'ascii'), 'Times New Roman')
            self.assertIsNone(fonts.get(W+'asciiTheme'))
            self.assertEqual(copy.read('word/comments.xml'), b'preserved')
            self.assertEqual(list(root.itertext()), list(ET.fromstring(xml).itertext()))
            self.assertIsNotNone(root.find('.//'+W+'b'))
        self.assertEqual(audit(doc)['first_use'], audit(dest)['first_use'])
        self.assertEqual(audit(dest)['counts'], {1: 2})
        self.assertTrue(audit(dest)['uncovered'])
        self.assertTrue(audit(dest, True)['errors'])
