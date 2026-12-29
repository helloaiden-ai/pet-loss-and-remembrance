"""Regression checks for the released study. No individual data needed."""
import csv
import json
import re
import tempfile
import unittest
import xml.etree.ElementTree as ET
from copy import deepcopy
from pathlib import Path

from analysis.build import ROOT, build
from analysis.metrics import check, contrast, difference, differences, estimates, wilson


class StudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / 'data/counts.json').read_text(encoding='utf-8'))
        cls.groups = check(cls.data)

    def test_denominators(self):
        self.assertEqual(self.groups['all']['n'], 242)
        self.assertEqual(self.groups['experienced']['n'], 120)
        self.assertEqual(self.groups['other']['n'], 122)
        self.assertEqual(self.groups['all']['ceremony'], [136, 78, 28])
        self.assertEqual(sum(self.groups['all']['memorial'][:2]), 203)
        self.assertEqual(self.data['service']['resembles'], 163)
        with (ROOT / 'data/quality.csv').open(encoding='utf-8') as f:
            items = list(csv.DictReader(f))
        self.assertEqual(len(items), self.data['audit']['included'])
        self.assertTrue(all(int(x['answered'])+int(x['blank']) == 242 for x in items))
        coverage = {x['item']: int(x['answered']) for x in items}
        self.assertEqual(coverage['recalled_feelings'], 120)
        self.assertEqual(coverage['requirements'], 217)
        self.assertEqual(coverage['perceived_ceremony_help'], 214)

    def test_product_choices(self):
        self.assertEqual(self.groups['all']['time_to_decide'], [45, 39])
        self.assertEqual(self.groups['experienced']['time_to_decide'], [30, 23])
        self.assertEqual(self.data['audit']['sensitivity']['time_to_decide'], [40, 33])
        table = self.groups['all']['ceremony_keepsake']
        self.assertEqual(table, [[87, 34, 15], [39, 26, 13], [6, 11, 11]])
        self.assertEqual(self.groups['experienced']['ceremony_keepsake'][0], [41, 18, 7])
        self.assertEqual(self.data['audit']['sensitivity']['ceremony_keepsake'][0], [67, 26, 13])
        self.assertEqual(self.data['likeness']['ceremony_important'], 73)
        bad = deepcopy(self.data)
        bad['experienced']['ceremony_keepsake'][0][0] -= 1
        bad['experienced']['ceremony_keepsake'][0][1] += 1
        with self.assertRaisesRegex(ValueError, 'keepsake margin'):
            check(bad)

    def test_overlap_without_double_counting(self):
        f = self.data['feelings']
        self.assertEqual(f['selected']['sadness'], 75)
        self.assertEqual(f['selected']['emptiness'], 68)
        self.assertEqual(f['selected']['guilt'], 67)
        self.assertEqual(f['core_count'], [9, 39, 45, 27])
        self.assertEqual(sum(f['pairs'].values()) - 2*f['core_count'][3], 72)
        self.assertEqual(f['outcomes']['sadness']['memorial'], [54, 21, 12, 33])
        self.assertEqual(f['outcomes']['guilt']['support'], [32, 35, 10, 43])

    def test_price_routing(self):
        service = self.data['service']
        self.assertEqual(service['price'], [43, 109, 50, 13, 2])
        self.assertEqual(service['price_missing_by_score'], [[25, 25], [29, 0], [188, 0]])
        self.assertEqual(service['requirements']['emotion'], 106)

    def test_venture(self):
        v = self.data['venture']
        self.assertEqual(v['cremation'], [56, 50])
        self.assertEqual(v['undecided'], [26, 16])
        self.assertEqual(v['storage'], [66, 31, 19, 8])
        self.assertEqual(v['ash_overlap'], [33, 34])
        self.assertEqual(v['production'], [88, 79, 69])
        self.assertEqual(v['use'][0], [104, 47, 40, 12])
        self.assertEqual(v['impressions'], [[104,76,30],[102,74,28]])
        self.assertEqual(v['prior_custom'],53)
        bad = deepcopy(self.data)
        bad['venture']['production'][1] = 90
        with self.assertRaisesRegex(ValueError,'production'):
            check(bad)

    def test_likeness_intersection(self):
        pilot = self.data['likeness']
        self.assertEqual([pilot['wants_and_likeness'], pilot['all_three']], [111, 104])
        self.assertEqual([pilot['prior_loss'], pilot['after_exclusions']], [53, 81])
        self.assertEqual([pilot['very_likely'], pilot['wait']], [66, 94])
        self.assertEqual([pilot['budget_2k_5k'], pilot['priced']], [65, 101])
        bad = deepcopy(self.data)
        bad['likeness']['all_three'] = 112
        with self.assertRaises(ValueError):
            check(bad)

    def test_cutoffs_and_history_check(self):
        prior = self.groups['experienced']
        self.assertEqual(prior['joint']['4'], [52, 40, 15, 13])
        self.assertEqual(prior['joint']['5'][0], 26)
        self.assertGreater(difference(*contrast(prior, 4))[0], 0)
        self.assertLess(difference(*contrast(prior, 5))[0], 0)
        self.assertEqual(sum(self.data['audit']['flagged'][:3]), 40)
        self.assertEqual(self.data['audit']['sensitivity']['n'], 202)

    def test_interval_properties(self):
        self.assertAlmostEqual(wilson(72, 120)[0], .51056, places=5)
        self.assertAlmostEqual(wilson(72, 120)[1], .68324, places=5)
        self.assertAlmostEqual(wilson(0, 10)[0], 0)
        self.assertAlmostEqual(wilson(10, 10)[1], 1)
        for k, n in [(0, 0), (3, 2), (-1, 5)]:
            with self.assertRaises(ValueError):
                wilson(k, n)
        a, b = (54, 75), (12, 45)
        d, low, high = difference(a, b)
        reverse = difference(b, a)
        self.assertAlmostEqual(d, 0.4533333)
        self.assertAlmostEqual(low, -reverse[2])
        self.assertAlmostEqual(high, -reverse[1])

    def test_all_estimates(self):
        for group, field, criterion, k, n, p, left, right in estimates(self.data):
            with self.subTest(group=group, field=field, criterion=criterion):
                self.assertAlmostEqual(float(p), k/n, places=5)
                self.assertTrue(0 <= float(left) <= float(p) <= float(right) <= 1)
        for group, name, a, n, b, m, d, left, right in differences(self.data):
            with self.subTest(group=group, name=name):
                self.assertAlmostEqual(float(d), a/n - b/m, places=5)
                self.assertTrue(-1 <= float(left) <= float(d) <= float(right) <= 1)

    def test_inconsistent_counts_rejected(self):
        bad = deepcopy(self.data)
        bad['feelings']['outcomes']['sadness']['memorial'][0] += 1
        with self.assertRaises(ValueError):
            check(bad)

    def test_rebuild_matches_release(self):
        paths = ['docs/index.html', 'docs/research.html', 'docs/overlap.svg', 'docs/emotions.svg',
                 'data/estimates.csv', 'data/differences.csv']
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp))
            for path in paths:
                self.assertEqual((Path(tmp)/path).read_bytes(), (ROOT/path).read_bytes(), path)

    def test_reports_are_portable(self):
        for name in ['emotions', 'overlap']:
            ET.parse(ROOT / f'docs/{name}.svg')
        pages = {name:(ROOT / 'docs' / name).read_text(encoding='utf-8')
                 for name in ('index.html', 'research.html')}
        html = ''.join(pages.values())
        self.assertNotIn('{{', html)
        self.assertNotRegex(html, r'(?i)<(?:script|link|img)[^>]+(?:src|href)="https?://')
        for path in [*ROOT.glob('docs/*'), *ROOT.glob('data/*'), ROOT / 'analysis.ipynb',
                     ROOT / 'README.md', ROOT / 'REPORT.md']:
            if path.name == 'memorial-concepts.jpg':
                self.assertTrue(path.read_bytes().startswith(b'\xff\xd8'))
                continue
            if path.name == 'brief.pdf':
                self.assertTrue(path.read_bytes().startswith(b'%PDF-'))
                continue
            text = path.read_text(encoding='utf-8')
            self.assertNotRegex(text, r'[\u4e00-\u9fff]|[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}|[A-Z]:[\\/]')
            if path.suffix == '.md':
                for link in re.findall(r'\]\(([^)]+)\)', text):
                    filename, _, anchor = link.partition('#')
                    if filename.startswith('https://'):
                        base = 'https://helloaiden-ai.github.io/pet-loss-and-remembrance/'
                        self.assertIn(filename, [base, base + 'brief.pdf', base+'research.html'])
                        if filename.endswith('brief.pdf'):
                            self.assertTrue((ROOT / 'docs/brief.pdf').is_file())
                        self.assertTrue(not anchor or f'id="{anchor}"' in pages[filename[len(base):] or 'index.html'])
                        continue
                    target = path.parent / filename if filename else path
                    self.assertTrue(target.is_file(), link)
                    if anchor:
                        content = target.read_text(encoding='utf-8')
                        if target.suffix == '.html':
                            self.assertIn(f'id="{anchor}"', content)
                        elif target.suffix == '.md':
                            headings = re.findall(r'^#+ (.+)$', content, re.M)
                            self.assertIn(anchor, [re.sub(r'[^a-z0-9 -]', '', h.lower()).replace(' ', '-')
                                                   for h in headings])

    def test_only_numeric_public_counts_and_dates(self):
        def visit(node):
            if isinstance(node, dict):
                for value in node.values():
                    visit(value)
            elif isinstance(node, list):
                for value in node:
                    visit(value)
            elif isinstance(node, str):
                self.assertRegex(node, r'^\d{4}-\d{2}-\d{2}$')
            else:
                self.assertIsInstance(node, (int, float))
        visit(self.data)


if __name__ == '__main__':
    unittest.main()
