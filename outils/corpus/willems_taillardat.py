#!/usr/bin/env python3
"""Indexation et recherche plein texte (SQLite FTS5) sur les corpus locaux Alphonse Willems et Jean Taillardat.

Les textes sources et la base SQLite (.sources/web/willems_taillardat.sqlite) restent dans .sources/
(ignoré par git). Ce script ne contient aucun texte protégé.

Usage :
  python3 outils/corpus/willems_taillardat.py --indexer
  python3 outils/corpus/willems_taillardat.py 'χοάνη'
  python3 outils/corpus/willems_taillardat.py 'τῆς χώρας οὕνεκα' -a taillardat
  python3 outils/corpus/willems_taillardat.py 'ποσθαλίσκος' --souple
  python3 outils/corpus/willems_taillardat.py 'Thesm 289' --stats
"""
import argparse
import re
import sqlite3
import sys
import time
import unicodedata
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent
DB_PATH = RACINE / ".sources" / "web" / "willems_taillardat.sqlite"

SOURCES = [
    # (auteur, dossier, glob, statut)
    ("willems", RACINE / ".sources" / "web" / "willems" / "transcriptions_verifiees", "*.md", "verifie"),
    ("taillardat", RACINE / ".sources" / "web" / "taillardat" / "transcriptions_verifiees", "*.md", "verifie"),
    ("willems", RACINE / ".sources" / "web" / "willems" / "transcriptions", "*.txt", "ocr"),
    ("taillardat", RACINE / ".sources" / "web" / "taillardat" / "transcriptions", "*.txt", "ocr"),
]


def norm_fr_grc(texte: str) -> str:
    """Normalise à la fois le français (sans accents, minuscules) et le grec polytonique."""
    t = unicodedata.normalize("NFD", texte.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    t = t.replace("ς", "σ").replace("œ", "oe").replace("æ", "ae")
    t = re.sub(r"['’ʼ᾽᾿\"«»()\[\]{}.,;:!?—–\-/·•…]+", " ", t)
    return " ".join(t.split())


def norm_souple(texte: str) -> str:
    """Forme pliée pour absorber les confusions typographiques Didot (κ/χ, β/δ/θ)."""
    t = norm_fr_grc(texte)
    # Pliage grec : κ=χ, β=δ=θ, ξ/ζ=σ, η/ι/υ tolérance modérée uniquement sur κ/χ et β/δ
    t = t.replace("χ", "κ").replace("β", "δ")
    return t


def decouper_pages(chemin: Path, statut: str):
    """Découpe un .txt (séparateur \\f) ou un .md vérifié (repères ### [p. ...]) en pages indexables."""
    brut = unicodedata.normalize("NFC", chemin.read_text(encoding="utf-8", errors="replace"))
    if statut == "verifie":
        # Découpage par repères ### [...] (ex. ### [p. ...], ### [Tome I, p. ...], etc.)
        morceaux = re.split(r"(?=^###\s*\[)", brut, flags=re.M)
        pages = []
        for idx, m in enumerate(morceaux, 1):
            m = m.strip()
            if not m:
                continue
            pm = re.match(r"^###\s*\[([^\]]+)\]", m)
            repere = pm.group(1) if pm else f"section {idx}"
            pages.append((idx, repere, m))
        return pages
    else:
        morceaux = brut.split("\f")
        pages = []
        for idx, m in enumerate(morceaux, 1):
            lignes = [l for l in m.splitlines() if not l.startswith("#")]
            txt = "\n".join(lignes).strip()
            if not txt:
                continue
            first = txt.splitlines()[0].strip()
            pm = re.match(r"^\[([^\]]+)\]", first)
            repere = pm.group(1) if pm else f"p. {idx}"
            pages.append((idx, repere, txt))
        return pages


def construire_index():
    t0 = time.time()
    tmp = DB_PATH.with_suffix(".sqlite.tmp")
    tmp.unlink(missing_ok=True)
    con = sqlite3.connect(tmp)
    cur = con.cursor()
    cur.executescript("""
        PRAGMA journal_mode = OFF;
        PRAGMA synchronous = OFF;
        CREATE TABLE oeuvres (
            id INTEGER PRIMARY KEY,
            auteur TEXT NOT NULL,
            oeuvre TEXT NOT NULL,
            statut TEXT NOT NULL,
            chemin TEXT NOT NULL,
            pages INTEGER NOT NULL,
            chars INTEGER NOT NULL,
            greek_chars INTEGER NOT NULL
        );
        CREATE TABLE pages (
            id INTEGER PRIMARY KEY,
            oeuvre_id INTEGER NOT NULL REFERENCES oeuvres(id),
            num INTEGER NOT NULL,
            repere TEXT NOT NULL,
            texte TEXT NOT NULL,
            norm TEXT NOT NULL,
            souple TEXT NOT NULL
        );
        CREATE VIRTUAL TABLE pages_fts USING fts5(
            norm, content='pages', content_rowid='id', tokenize='unicode61'
        );
        CREATE VIRTUAL TABLE souple_fts USING fts5(
            souple, content='pages', content_rowid='id', tokenize='unicode61'
        );
    """)

    n_oeuvres = n_pages = 0
    for auteur, dossier, motif, statut in SOURCES:
        if not dossier.exists():
            continue
        for p in sorted(dossier.glob(motif)):
            # Ne pas dupliquer l'extrait Thesmophories déjà présent dans Tome II + version vérifiée
            if p.name == "Willems_1919_Tome2_Les_Thesmophories_Traduction_Notes_Index.txt":
                continue
            pages = decouper_pages(p, statut)
            brut_all = "\n".join(t for _, _, t in pages)
            gr = sum(1 for c in brut_all if ("\u0370" <= c <= "\u03ff") or ("\u1f00" <= c <= "\u1fff"))
            rel = str(p.relative_to(RACINE))
            cur.execute(
                "INSERT INTO oeuvres(auteur, oeuvre, statut, chemin, pages, chars, greek_chars) VALUES (?,?,?,?,?,?,?)",
                (auteur, p.stem, statut, rel, len(pages), len(brut_all), gr),
            )
            oid = cur.lastrowid
            n_oeuvres += 1
            for num, repere, txt in pages:
                cur.execute(
                    "INSERT INTO pages(oeuvre_id, num, repere, texte, norm, souple) VALUES (?,?,?,?,?,?)",
                    (oid, num, repere, txt, norm_fr_grc(txt), norm_souple(txt)),
                )
                n_pages += 1

    cur.execute("INSERT INTO pages_fts(pages_fts) VALUES ('rebuild')")
    cur.execute("INSERT INTO souple_fts(souple_fts) VALUES ('rebuild')")
    con.commit()
    con.close()
    tmp.replace(DB_PATH)
    print(f"Index construit : {n_oeuvres} œuvres, {n_pages} pages → {DB_PATH.relative_to(RACINE)} ({DB_PATH.stat().st_size//1024} KB, {time.time()-t0:.2f}s)")


def afficher_stats(con):
    cur = con.cursor()
    print("=== STATISTIQUES INDEX WILLEMS & TAILLARDAT ===")
    for row in cur.execute("""
        SELECT auteur, statut, COUNT(*), SUM(pages), SUM(chars), SUM(greek_chars)
        FROM oeuvres GROUP BY auteur, statut ORDER BY auteur, statut DESC
    """):
        print(f"  {row[0]:11s} | {row[1]:8s} | {row[2]:2d} œuvres | {row[3]:4d} pages | {row[4]:9,d} ch | {row[5]:7,d} gr")


def chercher(con, requete: str, auteur=None, oeuvre=None, verifie=False, souple=False, limite=25):
    tbl = "souple_fts" if souple else "pages_fts"
    q_norm = norm_souple(requete) if souple else norm_fr_grc(requete)
    # Conserver les opérateurs booléens majuscules ou guillemets si fournis
    if '"' in requete:
        # Normaliser l'intérieur des guillemets
        parts = []
        for m in re.finditer(r'"([^"]+)"|(\S+)', requete):
            if m.group(1):
                fn = norm_souple if souple else norm_fr_grc
                parts.append(f'"{fn(m.group(1))}"')
            else:
                tok = m.group(2)
                parts.append(tok if tok in ("AND", "OR", "NOT") else (norm_souple(tok) if souple else norm_fr_grc(tok)))
        fts_q = " ".join(p for p in parts if p)
    else:
        fts_q = q_norm

    sql = f"""
        SELECT o.auteur, o.oeuvre, o.statut, p.repere, p.texte, o.chemin
        FROM {tbl} f
        JOIN pages p ON p.id = f.rowid
        JOIN oeuvres o ON o.id = p.oeuvre_id
        WHERE {tbl} MATCH ?
    """
    params = [fts_q]
    if auteur:
        sql += " AND o.auteur = ?"
        params.append(auteur.lower())
    if oeuvre:
        sql += " AND lower(o.oeuvre) LIKE ?"
        params.append(f"%{oeuvre.lower()}%")
    if verifie:
        sql += " AND o.statut = 'verifie'"
    sql += " ORDER BY (o.statut = 'verifie') DESC, bm25(" + tbl + ") LIMIT ?"
    params.append(limite)

    rows = con.execute(sql, params).fetchall()
    print(f"=== {len(rows)} résultat(s) pour « {requete} » ({'souple' if souple else 'normalisé'}) ===")
    mots = [w for w in q_norm.split() if len(w) >= 2]
    for aut, oeu, st, rep, txt, ch in rows:
        # Trouver un extrait centré sur le premier mot trouvé
        extrait = " ".join(txt.split())
        fn = norm_souple if souple else norm_fr_grc
        pos = -1
        for m in mots:
            idx = fn(extrait).find(m)
            if idx != -1:
                pos = idx
                break
        if pos != -1:
            deb = max(0, pos - 90)
            extrait = ("…" if deb > 0 else "") + extrait[deb:deb + 260] + "…"
        else:
            extrait = extrait[:240] + "…"
        tag = "[VÉRIFIÉ]" if st == "verifie" else "[OCR]    "
        print(f"  {tag} {aut.capitalize():10s} | {oeu} ({rep})")
        print(f"           {extrait}")
        print(f"           → {ch}")


def main():
    ap = argparse.ArgumentParser(description="Indexation et recherche FTS5 sur Willems et Taillardat.")
    ap.add_argument("requete", nargs="?", help="Mots, expression entre guillemets ou grec polytonique")
    ap.add_argument("--indexer", action="store_true", help="Reconstruire .sources/web/willems_taillardat.sqlite")
    ap.add_argument("--stats", action="store_true", help="Afficher les statistiques de l'index")
    ap.add_argument("-a", "--auteur", choices=["willems", "taillardat"], help="Filtrer par auteur")
    ap.add_argument("-o", "--oeuvre", help="Filtrer par sous-chaîne du nom d'œuvre")
    ap.add_argument("--verifie", action="store_true", help="Limiter aux transcriptions vérifiées à l'œil")
    ap.add_argument("--souple", action="store_true", help="Activer le pliage OCR Didot (κ=χ, β=δ)")
    ap.add_argument("-n", "--limite", type=int, default=15, help="Nombre maximal de résultats")
    args = ap.parse_args()

    if args.indexer:
        construire_index()
        if not args.requete and not args.stats:
            return
    if not DB_PATH.exists():
        sys.exit(f"Base absente : {DB_PATH}. Lancer d'abord --indexer.")
    con = sqlite3.connect(DB_PATH)
    if args.stats:
        afficher_stats(con)
    if args.requete:
        chercher(con, args.requete, auteur=args.auteur, oeuvre=args.oeuvre,
                 verifie=args.verifie, souple=args.souple, limite=args.limite)
    con.close()


if __name__ == "__main__":
    main()
