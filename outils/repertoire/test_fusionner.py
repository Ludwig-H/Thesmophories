#!/usr/bin/env python3
"""Régressions de la concordance et de la lecture des relevés critiques."""
import unittest
from unittest.mock import patch, mock_open

import fusionner
from fusionner import concordance


class Concordance(unittest.TestCase):
    def test_priere(self):
        tete, lignes = concordance.charger()
        index = {ligne[0]: dict(zip(tete, ligne)) for ligne in lignes}
        for v in '297 298 299 303 304 308 309'.split():
            with self.subTest(v=v):
                self.assertEqual(index[v]['brunck1783'], v)
                self.assertIn('Brunck 1783', index[v]['notes'])
                self.assertNotEqual(index[v]['invernizi1794'], v)

    def test_numero(self):
        self.assertEqual(concordance.analyser('~(297–300)'), (['297', '298', '299', '300'], True, True))
        self.assertEqual(concordance.analyser('1187b*'), (['1187b', '1187'], False, False))
        self.assertEqual(concordance.analyser('—'), ([], False, False))
        with self.assertRaisesRegex(ValueError, 'Blaydes'):
            concordance.analyser('glose supprimée par Blaydes')

    def test_ligne_fautive(self):
        entete = 'usuel\tincipit\tbrunck1783\tnotes\n'
        for contenu, cause in [('298\t[…]\tglose\n', 'colonnes'),
                              ('298\t[…]\tglose\t\n', 'brunck1783')]:
            with patch('builtins.open', mock_open(read_data=entete + contenu)):
                with self.assertRaisesRegex(ValueError, rf'concordance_vers.tsv:2 .*298.*{cause}'):
                    concordance.charger()


class Releves(unittest.TestCase):
    def test_fiche_abimee_entre_deux_fiches(self):
        contenu = '{"v":"910"}\n\n{"v":}\n{"v":"911"}\n'
        with patch('builtins.open', mock_open(read_data=contenu)):
            fiches = fusionner.releves('essai.jsonl')
            self.assertEqual(next(fiches), {'v': '910'})
            with self.assertRaisesRegex(ValueError, 'essai.jsonl:3:6'):
                next(fiches)

    def test_types_ambigus(self):
        for ligne in ['[]', '{"auteurs":"Küster"}', '{"temoins":[1]}', '{"adoptee_par_edition":"false"}']:
            with patch('builtins.open', mock_open(read_data=ligne)):
                with self.assertRaisesRegex(ValueError, 'essai.jsonl:1'):
                    list(fusionner.releves('essai.jsonl'))


if __name__ == '__main__':
    unittest.main()
