"""Prove degli script di sincronizzazione, senza rete: python -m unittest discover -s .github/sync"""
import json
import os
import tempfile
import unittest
from unittest import mock

import merge
import virustotal


class VirusTotal(unittest.TestCase):
    def results(self, *flagged, engines=60):
        found = {f'M{n}': {'category': 'undetected'} for n in range(engines)}
        return {**found, **{name: {'category': 'malicious', 'result': 'Trojan.Agent'} for name in flagged}}

    def test_i_sospetti_statistici_contano_solo_nel_totale(self):
        seen = {'Microsoft': 'Trojan:Win32/Wacatac.B!ml', 'Symantec': 'ML.Attribute.HighConfidence',
                'Trapmine': 'malicious.high.ml.score', 'Rising': 'Trojan.Kryptik@AI.92 (RDML:x)'}
        results = {**self.results(), **{name: {'category': 'malicious', 'result': threat} for name, threat in seen.items()}}
        self.assertTrue(virustotal.verdict(results)[0])
        for threat in ('Trojan:Win32/Emotet.A', 'Trojan.Html.Agent', None):
            results['Microsoft']['result'] = threat
            self.assertFalse(virustotal.verdict(results)[0], threat)

    def test_esito(self):
        self.assertTrue(virustotal.verdict(self.results())[0])
        self.assertTrue(virustotal.verdict(self.results('Minore', 'Altro'))[0])
        self.assertFalse(virustotal.verdict(self.results('A', 'B', 'C', 'D', 'E', 'F'))[0])
        self.assertFalse(virustotal.verdict(self.results('Microsoft'))[0])
        self.assertFalse(virustotal.verdict(self.results(engines=5))[0])

    def test_badge_con_il_file_piu_segnalato(self):
        answers = [self.results(), self.results('Minore', 'Altro')]
        with tempfile.TemporaryDirectory() as folder, \
             mock.patch.object(virustotal, 'send', return_value=('abc', 'id')), \
             mock.patch.object(virustotal, 'results_of', side_effect=answers), \
             mock.patch('sys.argv', ['virustotal.py', f'{folder}/esito.md', f'{folder}/badge.json', 'a.exe', 'b.exe']):
            virustotal.main()
            with open(f'{folder}/badge.json', encoding='utf-8') as file:
                self.assertEqual(json.load(file)['message'], 'OK · VirusTotal max 2/62')

    def test_un_file_segnalato_ferma_tutto(self):
        with tempfile.TemporaryDirectory() as folder, \
             mock.patch.object(virustotal, 'send', return_value=('abc', 'id')), \
             mock.patch.object(virustotal, 'results_of', return_value=self.results('Kaspersky')), \
             mock.patch('sys.argv', ['virustotal.py', f'{folder}/esito.md', f'{folder}/badge.json', 'app.exe']):
            with self.assertRaises(SystemExit):
                virustotal.main()
            self.assertFalse(os.path.exists(f'{folder}/badge.json'))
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
