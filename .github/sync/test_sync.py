"""Prove degli script di sincronizzazione, senza rete: python -m unittest discover -s .github/sync"""
import os
import tempfile
import unittest
from unittest import mock

import merge
import virustotal


class VirusTotal(unittest.TestCase):
    def results(self, *flagged, engines=60):
        found = {f'M{n}': {'category': 'undetected'} for n in range(engines)}
        return {**found, **{name: {'category': 'malicious'} for name in flagged}}

    def test_esito(self):
        self.assertTrue(virustotal.verdict(self.results())[0])
        self.assertTrue(virustotal.verdict(self.results('Minore', 'Altro'))[0])
        self.assertFalse(virustotal.verdict(self.results('A', 'B', 'C'))[0])
        self.assertFalse(virustotal.verdict(self.results('Microsoft'))[0])
        self.assertFalse(virustotal.verdict(self.results(engines=5))[0])

    def test_un_file_segnalato_ferma_tutto(self):
        with tempfile.TemporaryDirectory() as folder, \
             mock.patch.object(virustotal, 'analyse', return_value=('abc', self.results('Kaspersky'))), \
             mock.patch('sys.argv', ['virustotal.py', f'{folder}/esito.md', 'app.exe']):
            with self.assertRaises(SystemExit):
                virustotal.main()
            self.assertIn('Kaspersky', merge.read(f'{folder}/esito.md'))


class Unione(unittest.TestCase):
    def test_le_modifiche_del_fork_sono_ben_formate(self):
        for path, present, old, new, _ in merge.EDITS:
            self.assertIn(present, new, path)
            self.assertNotIn(present, old, path)

    def test_lo_strumento_rimette_le_modifiche(self):
        with tempfile.TemporaryDirectory() as folder:
            target, tool = os.path.join(folder, 'a.h'), os.path.join(folder, 'tool.py')
            merge.write(target, 'int a;')
            missing = [(target, 'int fork;', 'x', 'y')]
            with mock.patch.dict(os.environ, {'SYNC_TOOL_PATH': ''}):
                self.assertFalse(merge.repaired(missing))
            merge.write(tool, 'import json, sys\nopen(json.load(sys.stdin)[0][0], "w").write("int fork;")\n')
            with mock.patch.dict(os.environ, {'SYNC_TOOL_PATH': tool}):
                self.assertTrue(merge.repaired(missing))
            merge.write(target, 'int a;')
            merge.write(tool, 'pass\n')
            with mock.patch.dict(os.environ, {'SYNC_TOOL_PATH': tool}):
                self.assertFalse(merge.repaired(missing))


if __name__ == '__main__':
    unittest.main()
