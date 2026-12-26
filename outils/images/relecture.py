#!/usr/bin/env python3
"""Feuilleter R et préparer des planches en suivant les lignes du DiploXML.

    python3 outils/images/relecture.py
    python3 outils/images/relecture.py --verifier
    python3 outils/images/relecture.py --planche f171r:1-5 --comparer

Travaille sur les clichés du dépôt. Le fac-similé de 1904 recalé est facultatif.
Voir ravennas/segmentation/README.md pour la provenance des coordonnées.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import zipfile
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parents[2]
SEG = RACINE / "ravennas/segmentation"
XML = RACINE / "ravennas/transcription"
CLICHES = RACINE / "dossier_ravennas_thesmophories/folios_individuels_ff162v-177r"
PHOTOTYPIES = RACINE / ".travail/relecture_1904"
SORTIE = RACINE / ".travail/relecture"

# Rang dans la colonne du XML -> centre de la ligne sur le cliché, en pixels.
# Les cinq lignes suivantes n'ont pas de bande à elles dans le découpage brut.
OMISES = {
    "f168r": {43: 2195},
    "f171r": {3: 498},
    "f177r": {4: 544, 8: 727, 25: 1480},
}
# Conserver la ligne d'insertion et montrer *aussi* les ajouts là où ils sont.
# Les deux ajouts courts en tête de ligne sont déjà dans la bande principale.
AJOUTS = {
    ("f162v", 33): (1446, 1786, 1820, 1944),
    ("f164v", 4): (92, 541, 709, 646),
    ("f169v", 38): (528, 1908, 752, 2017),
    ("f170r", 11): (1060, 742, 1632, 819),
    ("f175v", 20): (231, 2130, 1018, 2345),
    ("f176v", 15): (716, 962, 905, 1065),
}


def reperes(folio, seg, nombre):
    """Associer les rangs aux segments sans modifier les données géométriques."""
    w, h = seg["taille"]
    g, d = (seg["colonne"][k] for k in ("gauche", "droite"))
    brutes = list(seg["lignes"])
    if [l["index"] for l in brutes] != list(range(1, len(brutes) + 1)):
        raise ValueError(f"{folio} : index géométriques désordonnés")
    if folio == "f175v":
        # Les bandes 44 et 45 ne voient que la fin des deux lignes du supplément.
        if len(brutes) != 45 or brutes[43]["coeur"][1] < 2180:
            raise ValueError("f175v : vérifier de nouveau la marge inférieure")
        brutes = brutes[:43]
    omissions = OMISES.get(folio, {})
    if len(brutes) + len(omissions) != nombre:
        raise ValueError(f"{folio} : revoir le décompte des lignes et les exceptions")
    it = iter(brutes)
    dernier = None
    for n in range(1, nombre + 1):
        if n in omissions:
            y = omissions[n]
            indice = None
            x0, y0, x1, y1 = g, y, d, y
        else:
            li = next(it)
            indice = li["index"]
            # Centre estimé dans la colonne, pas dans la marge d'une page inclinée.
            y = round(li["a"] + li["b"] * ((g + d) / 2))
            x0, y0, x1, y1 = li["decoupe"]
        if dernier is not None:
            # La réglure vide est voulue entre le titre et le v. 1, et avant le bandeau.
            nb_pas = 2 if (folio, n) in {("f162v", 2), ("f177r", 24)} else 1
            if abs(y - dernier - nb_pas * seg["pas"]) > seg["pas"] * 0.48:
                raise ValueError(f"{folio} l. {n} : intervalle vertical à contrôler")
        dernier = y
        # Un sigle ou une fin de vers peuvent être hors de la boîte automatique.
        # Ainsi au f. 177r l. 20 le segment 18 finit au tiers du vers.
        x0 = max(0, min(g - 190, x0 - 20))
        x1 = min(w, max(d + 100, x1 + 20))
        y0, y1 = max(0, min(y0 - 4, y - 40)), min(h, max(y1 + 5, y + 36))
        if not (x0 < x1 and y0 < y < y1):
            raise ValueError(f"{folio} l. {n} : coordonnées hors cliché")
        yield {"n": n, "segment": indice, "y": y, "boite": [x0, y0, x1, y1]}


def lire_page(folio):
    """Les ancres des scholies et les vers restent ceux du XML (même les suites)."""
    seg = json.loads((SEG / f"{folio}.json").read_text(encoding="utf-8"))
    racine = ET.parse(XML / f"{folio}.xml").getroot()
    if (seg["folio"] != folio or racine.get("folio") != folio[1:]
            or seg["source"] != racine.get("image")):
        raise ValueError(f"{folio} : identifiant ou nom du cliché discordant")
    lignes = racine.findall("lignes/l")
    if [l.get("n") for l in lignes] != [str(i + 1) for i in range(len(lignes))]:
        raise ValueError(f"{folio} : numérotation XML discontinue")
    hd = CLICHES / seg["source"]
    ancien = PHOTOTYPIES / folio / "1904_aligned.png"
    for chemin in (hd, ancien) if ancien.exists() else (hd,):
        with Image.open(chemin) as im:
            if list(im.size) != seg["taille"]:
                raise ValueError(f"{chemin} : dimensions différentes des repères")
    notes = defaultdict(list)
    for note in racine.findall("notes/note"):
        genre = "sch" if "sch" in note.attrib else "ligne"
        notes[genre, note.get(genre)].append("".join(note.itertext()).strip())

    def transcrire(el, genre):
        return {"xml": ET.tostring(el, encoding="unicode").strip(),
                "notes": notes.pop((genre, el.get("n")), [])}

    endroits = list(reperes(folio, seg, len(lignes)))
    for ligne, el in zip(endroits, lignes):
        ligne.update(transcrire(el, "ligne"), vers=el.get("v", ""), scholies=[])
        cle = (folio, ligne["n"])
        en_marge = any(e.get("place", "").startswith("mg-") for e in el.iter("add"))
        if en_marge != (cle in AJOUTS):
            raise ValueError(f"{cle} : revoir le repérage de l'ajout marginal")
        if en_marge:
            ligne["ajout"] = AJOUTS[cle]
    numeros = set()
    for s in racine.findall("scholies/sch"):
        ancre = int(s.get("ancre"))
        if not 1 <= ancre <= len(lignes) or s.get("n") in numeros:
            raise ValueError(f"{folio} : ancre ou numéro de scholie incorrect")
        numeros.add(s.get("n"))
        endroits[ancre - 1]["scholies"].append(dict(
            transcrire(s, "sch"), n=s.get("n"), place=s.get("place")))
    generales = notes.pop(("ligne", None), [])
    if notes:
        raise ValueError(f"{folio} : notes sans destinataire {list(notes)}")
    return dict(folio=folio, lignes=endroits, vers=racine.get("vers"), notes=generales,
                taille=seg["taille"], image=hd, ancien=ancien if ancien.exists() else None)


def recenser():
    pages = [lire_page(p.stem) for p in sorted(XML.glob("f[0-9][0-9][0-9][rv].xml"))]
    if len(pages) != 30:
        raise ValueError(f"{len(pages)} pages trouvées sur les 30 attendues")
    return pages


def indexer(pages, chemin):
    with chemin.open("w", newline="", encoding="utf-8") as flux:
        t = csv.writer(flux, delimiter="\t", lineterminator="\n")
        t.writerow(("folio", "ligne_xml", "segment", "centre_y", "vers_xml", "scholies",
                    "x0", "y0", "x1", "y1", "ajout_x0_y0_x1_y1"))
        for p in pages:
            for l in p["lignes"]:
                t.writerow((p["folio"], l["n"], l["segment"], l["y"], l["vers"],
                            ",".join(s["n"] for s in l["scholies"]), *l["boite"],
                            ",".join(map(str, l.get("ajout", ())))))


def html(contenu):
    donnees = json.dumps(contenu, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    modele = Path(__file__).with_name("relecture.html").read_text(encoding="utf-8")
    return modele.replace("/*DONNEES*/[]", donnees)


def generer_html(pages, chemin):
    def relatif(path):
        return Path(os.path.relpath(path, chemin.parent)).as_posix() if path else None

    contenu = [dict(p, image=relatif(p["image"]), ancien=relatif(p["ancien"])) for p in pages]
    chemin.write_text(html(contenu), encoding="utf-8")


def emporter(pages, chemin):
    """Copie autonome avec les clichés du dépôt. Les phototypies restent locales."""
    contenu = []
    with zipfile.ZipFile(chemin, "w") as archive:
        for page in pages:
            nom = f"images/{page['folio']}.jpg"
            archive.write(page["image"], nom)
            contenu.append(dict(page, image=nom, ancien=None))
        archive.writestr("index.html", html(contenu), compress_type=zipfile.ZIP_DEFLATED)


def planche(page, debut, fin, chemin, largeur=1800, comparer=False, pleine=False):
    """La règle des numéros est extérieure au cliché. Aucune lettre n'est redessinée."""
    if not 1 <= debut <= fin <= len(page["lignes"]):
        raise ValueError(f"Plage incorrecte pour {page['folio']} ({len(page['lignes'])} lignes)")
    if not 320 <= largeur <= 5000:
        raise ValueError("Choisir une largeur entre 320 et 5000 pixels")
    lignes = page["lignes"][debut - 1:fin]
    x0 = 0 if pleine else min(l["boite"][0] for l in lignes)
    x1 = page["taille"][0] if pleine else max(l["boite"][2] for l in lignes)
    y0 = min(l["boite"][1] for l in lignes)
    y1 = max(l["boite"][3] for l in lignes)
    vues = [("Classense", page["image"])]
    if comparer:
        if not page["ancien"]:
            raise ValueError(f"{page['folio']} : phototypie recalée indisponible")
        vues.append(("Sijthoff, 1904, recalé", page["ancien"]))
    marge, haut = 47, 32
    echelle = (largeur - marge) / (x1 - x0)
    hauteur = round((y1 - y0) * echelle)
    if largeur * (haut + hauteur) * len(vues) > 90_000_000:
        raise ValueError("Planche trop grande, réduire la largeur ou le nombre de lignes")
    plan = Image.new("RGB", (largeur, (haut + hauteur) * len(vues)), "#faf9f5")
    plume = ImageDraw.Draw(plan)
    police = ImageFont.truetype(str(RACINE / "edition/polices/EBGaramond-Bold.otf"), 19)
    for i, (nom, source) in enumerate(vues):
        offset = i * (haut + hauteur)
        plume.text((7, offset + 3), f"{page['folio']}   {nom}    x {x0}–{x1}   y {y0}–{y1}",
                   font=police, fill="#234941")
        with Image.open(source) as im:
            crop = im.crop((x0, y0, x1, y1))
            plan.paste(crop.resize((largeur - marge, hauteur), Image.Resampling.LANCZOS),
                       (marge, offset + haut))
        for l in lignes:
            cy = offset + haut + round((l["y"] - y0) * echelle)
            plume.text((8, cy), str(l["n"]), font=police, fill="#8f3823", anchor="lm")
            plume.line((33, cy, marge - 1, cy), fill="#8f3823", width=2)
    plan.save(chemin)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--verifier", action="store_true", help="contrôler les repères sans écrire")
    action.add_argument("--planche", metavar="f171r:1-5", help="une ligne ou une plage à agrandir")
    action.add_argument("--archive", action="store_true", help="joindre une copie ZIP transportable avec les clichés en couleur")
    parser.add_argument("--sortie", type=Path, default=SORTIE, help="dossier de travail")
    parser.add_argument("--largeur", type=int, default=1800, help="largeur de la planche en pixels")
    parser.add_argument("--comparer", action="store_true", help="ajouter la phototypie à la planche")
    parser.add_argument("--marges", action="store_true", help="inclure les deux marges sur la planche")
    args = parser.parse_args()
    try:
        if args.planche:
            m = re.fullmatch(r"(f\d{3}[rv]):(\d+)(?:-(\d+))?", args.planche)
            if not m:
                parser.error("Format attendu pour --planche f171r:3 ou f171r:1-5")
            f, debut, fin = m.groups()
            page = lire_page(f)
            args.sortie.mkdir(parents=True, exist_ok=True)
            nom = f"{f}_{debut}-{fin or debut}" + ("_marges" if args.marges else "")
            chemin = args.sortie / (nom + ("_double" if args.comparer else "") + ".png")
            planche(page, int(debut), int(fin or debut), chemin, args.largeur, args.comparer, args.marges)
            print(chemin)
            return
        if args.comparer or args.marges:
            parser.error("--comparer et --marges s'emploient avec --planche")
        pages = recenser()
        lignes = [l for p in pages for l in p["lignes"]]
        print(f"{len(pages)} pages, {len(lignes)} lignes, "
              f"{sum(len(l['scholies']) for l in lignes)} scholies, "
              f"{sum('ajout' in l for l in lignes)} lignes avec ajout marginal, "
              f"{sum(bool(p['ancien']) for p in pages)} phototypies recalées")
        if not args.verifier:
            args.sortie.mkdir(parents=True, exist_ok=True)
            indexer(pages, args.sortie / "index.tsv")
            generer_html(pages, args.sortie / "index.html")
            print(args.sortie / "index.html")
            if args.archive:
                cible = args.sortie / "Ravennas.zip"
                emporter(pages, cible)
                print(cible)
    except (OSError, ValueError, ET.ParseError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
