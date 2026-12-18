import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RegistrationTests(unittest.TestCase):
    def test_discovery_inventory(self):
        directory = ROOT/'.agents/skills'
        entries = [dict(name='local:'+p.name, path=str((p/'SKILL.md').resolve()),
                        scope='repo', enabled=True) for p in directory.iterdir()]
        core = next(x for x in entries if x['name'] == 'local:writing-core')
        for kind in ['valid', 'duplicate', 'disabled', 'wrong-name', 'wrong-path', 'global']:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as d:
                data = [x for x in entries if x != core]
                modified = dict(core)
                if kind == 'duplicate':
                    data.append(core)
                if kind == 'disabled':
                    modified['enabled'] = False
                if kind == 'wrong-name':
                    modified['name'] = 'local:other'
                if kind == 'wrong-path':
                    modified['path'] = str(ROOT/'SKILL.md')
                if kind == 'global':
                    modified['scope'] = 'user'
                data.append(modified)
                p = Path(d)/'discovery.json'
                p.write_text(json.dumps({'data': [{'skills': data}]}), encoding='utf-8')
                run = subprocess.run([sys.executable, str(ROOT/'scripts/check_codex_skills.py'),
                                      '--discovery-json', str(p)], capture_output=True)
                self.assertEqual(run.returncode, 0 if kind == 'valid' else 1, run.stdout+run.stderr)
                if kind != 'valid':
                    self.assertIn(b'writing-core: expected', run.stdout)
