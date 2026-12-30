"""Verify the standalone reader contains this edition's reviewed vocabulary."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import unicodedata
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TaskSearchTests(unittest.TestCase):
    def test_published_terms_and_local_code(self):
        page = (ROOT / 'docs/index.html').read_text(encoding='utf-8')
        terms = json.loads((ROOT / 'search_terms.json').read_text(encoding='utf-8'))
        script = (ROOT / 'task_search.js').read_text(encoding='utf-8')
        self.assertIn(script, page)
        self.assertNotRegex(script, r'\b(?:fetch|XMLHttpRequest|sendBeacon|localStorage|sessionStorage)\b')
        # Coding location grammar is exercised in the coding reader's browser suite.
        self.assertIn('eligible && coding && locations && query', script)
        self.assertNotIn('__LOCATION_SCRIPT__', page)
        embedded = re.search(r'<script id="search-terms" type="application/json">(.*?)</script>',page,re.S)
        self.assertEqual(json.loads(embedded[1]), terms)
        self.assertNotRegex(embedded[1], r'\b(?:bfm|asa|rca)-[a-z0-9]')
        ids, phrases = set(), {}
        for entry in terms['terms']:
            key = entry['key']
            self.assertNotIn(key, ids)
            ids.add(key)
            self.assertTrue(entry['label'].strip())
            self.assertIn(entry['field'], {'input','output','any','require'})
            if entry['field']!='require':
                self.assertTrue(entry['evidence'])
                self.assertEqual(len(entry['evidence']), len(set(entry['evidence'])), f'duplicate evidence in {key}')
            self.assertTrue(entry['phrases'])
            for phrase in entry['phrases']:
                normalized = re.sub(r'[_\W]+', ' ', unicodedata.normalize('NFKC',phrase).lower().replace('&',' and ')).strip()
                self.assertTrue(normalized)
                self.assertEqual(phrases.setdefault(normalized,key), key, normalized)
        self.assertTrue(ids)

    def test_reader_io_arrow_and_multiclause_splitting(self):
        reader = (ROOT / 'index_reader.js').read_text(encoding='utf-8')
        match = re.search(r'(function splitIO\(io\)\s*\{[\s\S]*?\n  \})', reader)
        self.assertIsNotNone(match, 'splitIO helper not found in index_reader.js')
        node = shutil.which('node')
        if not node:
            self.skipTest('node runtime not available')
        cases = [
            ('SMILES <-> natural-language description',
             'SMILES', 'natural-language description'),
            ('Amino acid sequence <-> 3Di structure token string; encoder also yields embeddings',
             'Amino acid sequence', '3Di structure token string  encoder also yields embeddings'),
            ('Protein sequence ↔ 3D structure', 'Protein sequence', '3D structure'),
            ('DNA sequence ⇆ chromatin state', 'DNA sequence', 'chromatin state'),
            ('RNA sequence ⇄ secondary structure', 'RNA sequence', 'secondary structure'),
            ('Coding sequence -> codon embeddings; protein sequence -> synonymous CDS',
             'Coding sequence  protein sequence', 'codon embeddings synonymous CDS'),
            ('WSI tiles -> tile embeddings -> slide embedding; supports tile and slide representations',
             'WSI tiles', 'tile embeddings slide embedding  supports tile and slide representations'),
            ('Platform with no directional arrow', 'Platform with no directional arrow', ''),
        ]
        probe = (
            match.group(1)
            + '\nconst cases = ' + json.dumps(cases) + ';\n'
            + 'const results = cases.map(([io]) => splitIO(io));\n'
            + 'process.stdout.write(JSON.stringify(results));\n'
        )
        out = subprocess.check_output([node, '-e', probe], text=True)
        results = json.loads(out)
        for (io_text, exp_in, exp_out), got in zip(cases, results):
            self.assertEqual(re.sub(r'\s+', ' ', got['input']), re.sub(r'\s+', ' ', exp_in), io_text)
            self.assertEqual(re.sub(r'\s+', ' ', got['output']), re.sub(r'\s+', ' ', exp_out), io_text)
            self.assertNotIn('<', got['input'], io_text)
