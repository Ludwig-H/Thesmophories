"""Tests sur les sources du dépôt. Exécuter avec python3 outils/images/test_relecture.py."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

from PIL import Image

if __package__:
    from . import relecture as r
else:
    import relecture as r


class Relecture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        racine = r.RACINE / ".travail"
        racine.mkdir(exist_ok=True)
        cls.dossier = tempfile.TemporaryDirectory(dir=racine)
        cls.addClassCleanup(cls.dossier.cleanup)
        cls.d = Path(cls.dossier.name)
        # Même fonctionnement sur une copie sans les planches de 1904.
        with patch.object(r, "PHOTOTYPIES", cls.d):
            cls.pages = {p["folio"]: p for p in r.recenser()}

    def ligne(self, f, n):
        li = self.pages[f]["lignes"][n - 1]
        self.assertEqual(li["n"], n)
        return li

    def test_decompte(self):
        tout = [l for p in self.pages.values() for l in p["lignes"]]
        self.assertEqual(len(tout), 1283)
        self.assertEqual(sum(len(l["scholies"]) for l in tout), 461)
        self.assertEqual(sum(l["segment"] is None for l in tout), 5)
        self.assertEqual(sum("ajout" in l for l in tout), 6)
        for p in self.pages.values():
            w, h = p["taille"]
            for l in p["lignes"]:
                for nom in {"boite", "ajout"}.intersection(l):
                    a, b, c, d = l[nom]
                    self.assertTrue(0 <= a < c <= w and 0 <= b < d <= h)

    def test_reperes(self):
        for f, n, v, s in [
            ("f162v", 1, "", 1), ("f162v", 2, "1", 2),
            ("f168r", 43, "508", None), ("f171r", 2, "", 2),
            ("f171r", 3, "724", None), ("f171r", 4, "725", 3),
            ("f171r", 40, "760", 39), ("f175r", 41, "1080", 41),
            ("f175r", 42, "1080", 42), ("f175v", 20, "1101,1102,1103", 20),
            ("f175v", 43, "1126", 43), ("f177r", 20, "1227,1228", 18),
            ("f177r", 23, "1231", 21), ("f177r", 24, "", 22),
            ("f177r", 25, "", None), ("f177r", 37, "", 34),
        ]:
            with self.subTest(f=f, n=n):
                l = self.ligne(f, n)
                self.assertEqual((l["vers"], l["segment"]), (v, s))
        self.assertIn("μεταβαλοῦ-", self.ligne("f171r", 3)["xml"])
        self.assertIn("ornement", self.ligne("f177r", 24)["xml"])
        self.assertGreater(self.ligne("f177r", 20)["boite"][2], 1220)
        self.assertLess(self.ligne("f175v", 20)["ajout"][0], 260)
        self.assertEqual([s["n"] for s in self.ligne("f170v", 33)["scholies"]], ["11", "12"])

    def test_changement_du_decoupage(self):
        seg = json.loads((r.SEG / "f171r.json").read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            list(r.reperes("f171r", seg, 42))
        seg["lignes"][2]["a"] -= 46
        with self.assertRaisesRegex(ValueError, "intervalle vertical"):
            list(r.reperes("f171r", seg, 43))

    def test_planches(self):
        p = self.pages["f171r"]
        dest = self.d / "exemple.png"
        with self.assertRaises(ValueError):
            r.planche(p, 0, 3, dest)
        with self.assertRaisesRegex(ValueError, "indisponible"):
            r.planche(p, 3, 5, dest, comparer=True)
        r.planche(p, 3, 5, dest, largeur=1200)
        with Image.open(dest) as im:
            self.assertEqual(im.width, 1200)
            h = im.height
        r.planche(dict(p, ancien=p["image"]), 3, 5, dest, largeur=1200, comparer=True)
        with Image.open(dest) as im:
            self.assertEqual(im.size, (1200, 2*h))

    def test_export(self):
        tsv = self.d / "index.tsv"
        r.indexer(self.pages.values(), tsv)
        self.assertEqual(len(tsv.read_text(encoding="utf-8").splitlines()), 1284)
        self.assertIn("\\u003c/script>", r.html(["</script>"]))
        cible = self.d / "exemple.zip"
        r.emporter([self.pages["f171r"]], cible)
        with zipfile.ZipFile(cible) as z:
            self.assertEqual(z.namelist(), ["images/f171r.jpg", "index.html"])
            doc = z.read("index.html").decode()
            self.assertIn('"image":"images/f171r.jpg"', doc)
            self.assertIn('"ancien":null', doc)
            self.assertNotIn("/*DONNEES*/", doc)


if __name__ == "__main__":
    unittest.main()
