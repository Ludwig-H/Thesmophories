#!/usr/bin/env python3
"""Compare les exemples du § 6 du guide aux lignes et scholies DiploXML.

Les notes du guide, abrégées, ne sont contrôlées que pour leur adresse.
L'espacement du grec fait partie de la transcription. Ne pas le normaliser.
"""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree as ET


R = Path(__file__).resolve().parents[2] / "ravennas"
TITRE = re.compile(
    r"^### Exemple \d+ : f\. (\d+[rv]), l\. (\d+) \(vv?\. (\d+)(?:–(\d+))?\)",
    re.MULTILINE,
)


def contenu(e):
    """Conserve les blancs entre deux balises, ignore l'ordre des attributs."""
    return e.tag, e.attrib, e.text, [(contenu(c), c.tail) for c in e]


class Exemples(unittest.TestCase):
    maxDiff = None

    def test_guide(self):
        guide = (R / "GUIDE_TRANSCRIPTION.md").read_text(encoding="utf-8")
        sections = re.split(r"(?=^### Exemple )", guide, flags=re.MULTILINE)[1:]
        self.assertGreaterEqual(len(sections), 5)
        for section in sections:
            with self.subTest(section=section.splitlines()[0]):
                titre = TITRE.match(section)
                self.assertIsNotNone(titre)
                folio, ligne, premier, dernier = titre.groups()
                vers = range(int(premier), int(dernier or premier) + 1)
                page = ET.parse(R / "transcription" / f"f{folio}.xml")
                bloc = re.search(r"^```xml\n(.*?)^```", section, re.S | re.M)
                self.assertIsNotNone(bloc)
                xml = ET.fromstring(f"<exemple>{bloc[1]}</exemple>")
                lignes = xml.findall("l")
                self.assertEqual(len(lignes), 1)
                self.assertEqual(lignes[0].get("n"), ligne)
                self.assertEqual(lignes[0].get("v"), ",".join(map(str, vers)))
                gloses = xml.findall("sch")
                self.assertEqual(bool(gloses), "et sa glose" in titre.string.splitlines()[0])
                for e in lignes + gloses:
                    if e.tag == "sch":
                        self.assertEqual(e.get("ancre"), ligne)
                    n = e.get("n")
                    attr = "ligne" if e.tag == "l" else "sch"
                    self.assertIsNotNone(xml.find(f"note[@{attr}='{n}']"))
                    source = page.find(f".//{e.tag}[@n='{n}']")
                    self.assertIsNotNone(source)
                    self.assertEqual(contenu(e), contenu(source))


if __name__ == "__main__":
    unittest.main()

