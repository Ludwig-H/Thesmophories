#!/usr/bin/env python3
"""OCR local d'un PDF ou d'une plage de pages avec Tesseract.

Produit un PDF cherchable (pages d'origine et couche de texte invisible) et, à côté
de lui, un fichier .txt séparé par des sauts de page, avec le numéro de chaque vue
dans le PDF source. Conserver les deux dans .sources/. Pour un PDF du Drive, utiliser
le dossier « OCR local/ » prévu par sources_drive.py.

  python3 outils/corpus/ocr_pdf.py SOURCE.pdf SORTIE.pdf --pages 437-560 --langues grc+ita --processus 2

Pages numérotées à partir de 1, bornes comprises. La reprise utilise les pages
achevées de .travail/ocr_pdf/<nom de la sortie>/<empreinte>/, y compris si la plage
change. Les anciens caches sans provenance restent sur disque, hors de la reprise.
Toute citation tirée du texte brut doit être vérifiée sur l'image de la page.
"""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

RACINE = Path(__file__).resolve().parents[2]


def dossier_cache(source, sortie, dpi, langues):
    """Sépare les homonymes et les OCR dont la source ou les réglages diffèrent."""
    with source.open("rb") as f:
        empreinte = hashlib.file_digest(f, "sha256").hexdigest()
    config = json.dumps({"source_sha256": empreinte, "dpi": dpi, "langues": langues, "psm": 3},
                        sort_keys=True) + "\n"
    cle = hashlib.sha256(config.encode()).hexdigest()[:24]
    dossier = RACINE / ".travail" / "ocr_pdf" / sortie.stem / cle
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / "parametres.json").write_text(config, encoding="utf-8")
    return dossier


def page_valide(base):
    """Tesseract crée les deux fichiers avant d'avoir fini. Une vraie page blanche est admise."""
    import pymupdf
    try:
        # read_text accepte une page sans texte mais rejette un fichier UTF-8 tronqué.
        texte = base.with_suffix(".txt").read_text(encoding="utf-8")
        with pymupdf.open(base.with_suffix(".pdf")) as doc:
            if len(doc) != 1 or doc.is_repaired:
                return False
            # Un fichier texte ramené accidentellement à 0 octet sur une page lue
            # par Tesseract ne doit pas faire passer cette page pour blanche.
            return bool(texte.strip()) or not doc[0].get_text().strip()
    except (OSError, UnicodeError, RuntimeError, ValueError):
        return False


def ocr_page(args):
    import pymupdf
    source, n, dpi, langues, dossier = args
    base = dossier / f"{n:04d}"
    if page_valide(base):
        return n, "déjà fait"
    # Les sorties en cours restent hors du cache lisible, même après un arrêt brutal.
    with tempfile.TemporaryDirectory(dir=dossier, prefix=f".{n:04d}-") as t:
        brouillon = Path(t) / "page"
        png = brouillon.with_suffix(".png")
        with pymupdf.open(source) as doc:
            doc[n - 1].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY).save(png)
        env = dict(os.environ, OMP_THREAD_LIMIT="1", TMPDIR=t)
        subprocess.run(["tesseract", str(png), str(brouillon), "-l", langues, "--psm", "3",
                        "--dpi", str(dpi), "-c", "textonly_pdf=1", "txt", "pdf"],
                       check=True, capture_output=True, env=env, timeout=1800)
        if not page_valide(brouillon):
            raise ValueError(f"OCR incomplet à la page {n} de {source}")
        # Le PDF sert de témoin de fin, y compris à la reprise d'un cache endommagé.
        base.with_suffix(".pdf").unlink(missing_ok=True)
        for ext in (".txt", ".pdf"):
            brouillon.with_suffix(ext).replace(base.with_suffix(ext))
    return n, "ok"


def assembler(source, sortie, numeros, dossier):
    """Assembler avant de remplacer les livrables d'une exécution précédente."""
    import pymupdf
    sortie.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dossier, prefix=".assemblage-") as t:
        pdf = Path(t) / "sortie.pdf"
        txt = pdf.with_suffix(".txt")
        with pymupdf.open(source) as doc, pymupdf.open() as out, txt.open("w", encoding="utf-8") as texte:
            for i, n in enumerate(numeros):
                base = dossier / f"{n:04d}"
                out.insert_pdf(doc, from_page=n - 1, to_page=n - 1)
                page = out[-1]
                with pymupdf.open(base.with_suffix(".pdf")) as couche:
                    page.show_pdf_page(page.rect, couche, 0, overlay=True)
                if i:
                    texte.write("\f")
                texte.write(f"[page PDF {n}]\n")
                texte.write(base.with_suffix(".txt").read_text(encoding="utf-8"))
            out.save(pdf, garbage=3, deflate=True)
        txt.replace(sortie.with_suffix(".txt"))
        pdf.replace(sortie)


def main():
    import pymupdf
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", type=Path)
    ap.add_argument("sortie", type=Path)
    ap.add_argument("--pages", help="a-b ou a (numéros de vues du PDF, à partir de 1)")
    ap.add_argument("--langues", default="grc+lat")
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("--processus", type=int, default=8)
    a = ap.parse_args()
    source, sortie = a.source.resolve(), a.sortie.resolve()
    if sortie.suffix.lower() != ".pdf":
        ap.error("la sortie doit être un fichier .pdf")
    if source in (sortie, sortie.with_suffix(".txt")):
        ap.error("la sortie écraserait la source")
    if min(a.dpi, a.processus) < 1:
        ap.error("--dpi et --processus doivent être strictement positifs")
    with pymupdf.open(source) as doc:
        total = len(doc)
    try:
        d, sep, f = (a.pages or f"1-{total}").partition("-")
        d, f = int(d), int(f if sep else d)
    except ValueError:
        ap.error("--pages attend un numéro ou une plage a-b")
    if not (1 <= d <= f <= total):
        ap.error(f"pages hors limites (1-{total})")
    dossier = dossier_cache(source, sortie, a.dpi, a.langues)
    numeros = range(d, f + 1)
    taches = [(str(source), n, a.dpi, a.langues, dossier) for n in numeros]
    with cf.ProcessPoolExecutor(a.processus) as ex:
        for k, (n, etat) in enumerate(ex.map(ocr_page, taches), 1):
            if k % 10 == 0 or k == len(taches):
                print(f"{k}/{len(taches)} pages (dernière : {n}, {etat})", flush=True)
    assembler(source, sortie, numeros, dossier)
    print(f"{len(numeros)} pages → {sortie} (+ {sortie.with_suffix('.txt').name})")


if __name__ == "__main__":
    main()
