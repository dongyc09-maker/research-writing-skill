"""Offline contract tests. No database calls or credentials."""
import contextlib
import io
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import scholar_search as search


class SearchTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'library.bib'
        self.a = dict(title='A', authors=['Jie Wang'], year=2024, doi='10.1234/A')
        self.b = dict(title='B', authors=['Min Wang'], year=2024)

    def run_cli(self, result, *args):
        err = io.StringIO()
        out = io.StringIO()
        with patch.object(sys, 'argv', ['search', 'test', *args]), \
                patch.object(search.ScholarSearch, '__init__', return_value=None), \
                patch.object(search.ScholarSearch, '_search_crossref', side_effect=[result]), \
                patch.object(search.ScholarSearch, '_search_arxiv', side_effect=TimeoutError), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                status = search.main()
            except SystemExit as exc:
                status = exc.code
        return status, out.getvalue(), err.getvalue()

    def test_failed_empty_partial(self):
        self.assertEqual(self.run_cli(TimeoutError())[0], 1)
        status, output, log = self.run_cli([])
        self.assertEqual((status, json.loads(output)), (0, []))
        self.assertIn('"empty"', log)
        status, output, log = self.run_cli([self.a], '--sources', 'crossref,arxiv')
        self.assertEqual((status, json.loads(output)[0]['title']), (3, 'A'))
        self.assertIn('"failed"', log)

    def test_protect_existing_and_race(self):
        self.path.write_bytes(b'original')
        for result in [[], TimeoutError(), [self.a]]:
            self.assertNotEqual(self.run_cli(result, '-o', str(self.path))[0], 0)
        with self.assertRaises(FileExistsError):
            search.save_candidates(self.path, '[1]', 'json', 1)
        self.assertEqual(self.path.read_bytes(), b'original')
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_only_publish_valid_nonempty_results(self):
        args = ['-o', str(self.path), '-f', 'bibtex']
        for result in [[], TimeoutError()]:
            self.run_cli(result, *args)
            self.assertFalse(self.path.exists())
        self.assertEqual(self.run_cli([self.b, self.b], *args)[0], 1)
        self.assertFalse(self.path.exists())
        self.assertEqual(self.run_cli([self.a, self.b], *args)[0], 0)
        self.assertEqual(self.path.read_text().count('@article'), 2)

    def test_keys_and_doi(self):
        duplicate = dict(self.a, doi='https://doi.org/10.1234/a')
        key = search.generate_cite_key
        self.assertEqual(key(self.a), key(duplicate))
        self.assertNotEqual(key(self.a), key(self.b))
        self.assertNotEqual(key(self.b), key(dict(self.b, title='C')))
        status, output, _ = self.run_cli([self.a, self.b, duplicate])
        self.assertEqual((status, len(json.loads(output))), (0, 2))
