"""Contrôles sans téléchargement. Depuis la racine, python3 outils/corpus/test_ocr_pdf.py."""
import contextlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import pymupdf

if __package__:
    from . import ocr_pdf
else:
    import ocr_pdf


class TestPages(unittest.TestCase):
    def setUp(self):
        travail = ocr_pdf.RACINE / ".travail"
        travail.mkdir(exist_ok=True)
        dossier = tempfile.TemporaryDirectory(dir=travail)
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        racine = patch.object(ocr_pdf, "RACINE", self.racine)
        racine.start()
        self.addCleanup(racine.stop)
        self.source = self.racine / "original.pdf"
        self.sortie = self.racine / "résultat.pdf"
        with pymupdf.open() as doc:
            for n in range(3):
                page = doc.new_page(width=240, height=120)
                if n == 1:
                    with pymupdf.open() as modele:
                        texte = modele.new_page(width=240, height=120)
                        texte.insert_text((32, 70), "ARISTOPHANE", fontsize=21)
                        page.insert_image(page.rect, pixmap=texte.get_pixmap(dpi=200))
            doc.save(self.source)

    def test_provenance(self):
        def cache(source, dpi=300, langues="grc"):
            return ocr_pdf.dossier_cache(source, self.sortie, dpi, langues)

        premier = cache(self.source)
        copie = self.racine / "copie.pdf"
        shutil.copyfile(self.source, copie)
        self.assertEqual(premier, cache(copie))
        self.assertNotEqual(premier, cache(copie, 350))
        self.assertNotEqual(premier, cache(copie, langues="grc+lat"))
        copie.write_bytes(b"autre source")
        self.assertNotEqual(premier, cache(copie))

    def test_blanc_troncature_et_reprise(self):
        # Deux fichiers créés au lancement de Tesseract ne garantissent pas la fin de l'OCR.
        base = self.racine / "0001"
        txt, pdf = base.with_suffix(".txt"), base.with_suffix(".pdf")
        txt.write_bytes(b"")
        pdf.write_bytes(b"%PDF-1.6\n")
        self.assertFalse(ocr_pdf.page_valide(base))
        args = (self.source, 1, 100, "grc", self.racine)

        def interruption(cmd, **kwargs):
            Path(cmd[2]).with_suffix(".txt").touch()
            Path(cmd[2]).with_suffix(".pdf").touch()
            raise subprocess.TimeoutExpired(cmd, 3)

        with patch.object(subprocess, "run", side_effect=interruption):
            with self.assertRaises(subprocess.TimeoutExpired):
                ocr_pdf.ocr_page(args)
        self.assertFalse(ocr_pdf.page_valide(base))
        with pymupdf.open() as d:
            d.new_page()
            d.save(pdf)
        self.assertTrue(ocr_pdf.page_valide(base))
        with patch.object(subprocess, "run") as lancement:
            self.assertEqual(ocr_pdf.ocr_page(args), (1, "déjà fait"))
            lancement.assert_not_called()
        txt.write_bytes(b"\xce")
        self.assertFalse(ocr_pdf.page_valide(base))
        txt.unlink()
        self.assertFalse(ocr_pdf.page_valide(base))
        with pymupdf.open() as d:
            d.new_page().insert_text((32, 70), "Texte")
            d.save(pdf)
        txt.touch()
        self.assertFalse(ocr_pdf.page_valide(base))
        txt.write_text("Texte", encoding="utf-8")
        self.assertTrue(ocr_pdf.page_valide(base))

    def test_erreur_assemblage_preserve_resultat(self):
        self.sortie.write_bytes(b"pdf precedent")
        txt = self.sortie.with_suffix(".txt")
        txt.write_bytes(b"texte precedent")
        with self.assertRaises((OSError, RuntimeError)):
            ocr_pdf.assembler(self.source, self.sortie, [1], self.racine)
        self.assertEqual(self.sortie.read_bytes(), b"pdf precedent")
        self.assertEqual(txt.read_bytes(), b"texte precedent")

    def test_limites(self):
        for out, opts in [(self.source, []), (self.sortie, ["--pages", "0-2"]),
                          (self.sortie, ["--pages", "4"]), (self.sortie, ["--pages", "3-1"]),
                          (self.sortie, ["--pages", "abc"]), (self.sortie, ["--processus", "0"])]:
            with self.subTest(out=out, opts=opts), patch.object(sys, "argv",
                    ["ocr_pdf.py", str(self.source), str(out)] + opts), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    ocr_pdf.main()
                self.assertEqual(exc.exception.code, 2)

    @unittest.skipUnless(shutil.which("tesseract"), "Tesseract absent")
    def test_extrait_sur_image(self):
        if "eng" not in subprocess.check_output(["tesseract", "--list-langs"], text=True).splitlines():
            self.skipTest("modèle anglais de Tesseract absent")
        def executer(plage):
            cmd = ["ocr_pdf.py", str(self.source), str(self.sortie), "--pages", plage,
                   "--processus", "2", "--dpi", "200", "--langues", "eng"]
            with patch.object(sys, "argv", cmd), contextlib.redirect_stdout(io.StringIO()) as log:
                ocr_pdf.main()
            return log.getvalue()

        self.assertIn("2/2", executer("2-3"))
        pages = self.sortie.with_suffix(".txt").read_text(encoding="utf-8").split("\f")
        self.assertEqual(len(pages), 2)
        self.assertIn("ARISTOPHANE", pages[0])
        self.assertTrue(pages[0].startswith("[page PDF 2]"))
        self.assertEqual(pages[1].strip(), "[page PDF 3]")
        with pymupdf.open(self.source) as src, pymupdf.open(self.sortie) as dst:
            self.assertEqual(len(dst), 2)
            self.assertFalse(src[1].get_text())
            self.assertIn("ARISTOPHANE", dst[0].get_text())
            for i, page in enumerate(dst):
                self.assertEqual(src[i + 1].get_pixmap().samples, page.get_pixmap().samples)
        self.assertIn("déjà fait", executer("2"))
        with pymupdf.open(self.sortie) as dst:
            self.assertEqual(len(dst), 1)
            self.assertIn("ARISTOPHANE", dst[0].get_text())


if __name__ == "__main__":
    unittest.main()
