#!/usr/bin/env python3
"""Dresse la liste des fichiers du Drive de l'auteur à indexer, sans la versionner.

Les fichiers du Drive sont téléchargés par un autre chantier dans .sources/drive/fichiers/
(sélection : .sources/drive/selection.json). Beaucoup sont des éditions sous droits
(Latte–Hansen–Cunningham, Theodoridis, Adler, Kassel–Austin…) : ils restent dans .sources/
(non versionné) et l'index qui en dérive aussi. Pour ne rien exposer dans le dépôt public,
la liste nominative est écrite dans .sources/corpus/sources_drive.tsv ; ce script ne contient
que des motifs.

La liste réunit :
  - les ouvrages de référence attendus (REGLES), présents ou non (sélection du chantier Drive) ;
  - tout autre fichier réellement présent (PDF, EPUB, ou .txt sans PDF jumeau) : catégorie
    « etudes » ; l'indexeur écarte ceux dont la couche texte n'est pas exploitable.
Sont exclus les doublons exacts (MD5) et les dossiers de travail de l'auteur (EXCLUS).

La colonne « traitement » dit comment lire le fichier : « couche » (couche texte du PDF, avec
rétablissement automatique des polices Kleinlogel) ou « hesychius:<tome> » (gloses découpées
par ocr_hesychius.py : .sources/corpus/hesychius/gloses.jsonl.gz).

  python3 outils/corpus/sources_drive.py        # puis relancer indexer.py

Colonnes du TSV : chemin (relatif à .sources/drive/fichiers/) | categorie | sigle | description | present | traitement
"""

import hashlib
import json
import os
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent.parent
DRIVE = RACINE / ".sources" / "drive"
SORTIE = RACINE / ".sources" / "corpus" / "sources_drive.tsv"

# Dossiers de travail de l'auteur (brouillons, articles) et pages unitaires HathiTrust dupliquées : jamais indexés
EXCLUS = re.compile(r"/Articles/|Grec - commentaire - traduction - apparat/|Willems/(?:uc1\.b4517639|mdp\.39015051095480|pdfs)/")

# (motif sur le chemin, catégorie, sigle — {1}, {2} = groupes du motif — et traitement éventuel)
# Catégorie None : fichier à ne jamais lire par sa couche texte.
REGLES = [
    # versions océrisées localement (outils/corpus/ocr_pdf.py) de PDF image, dans « OCR local/ » :
    # placées en tête pour l'emporter sur les règles de l'original
    (r"OCR local/Mastromarco-Totaro 2006, Tesmoforiazuse", "editions", "Mastromarco–Totaro 2006 (OCR)"),
    (r"OCR local/Mastromarco-Totaro 2006, introduzione", "editions", "Mastromarco–Totaro 2006, intr. (OCR)"),
    (r"OCR local/Eikasmos 7 \(1996\)", "etudes", "Eikasmos 7, 1996 (Degani, Thesm. 638) (OCR)"),
    (r"OCR local/Sommerstein 1994, Thesmophoriazusae", "editions", "Sommerstein 1994, extr. comm. (OCR)"),
    (r"OCR local/P\.Oxy\. LVI,", "papyrus", "P.Oxy. LVI 3839-3840 (OCR)"),
    (r"OCR local/P\.Oxy\. LXXVIII,", "papyrus", "P.Oxy. LXXVIII 5132 (OCR)"),
    (r"OCR local/Schorn 2004, Satyros", "fragments", "Schorn, Satyros (OCR)"),
    (r"OCR local/Taillardat, Les images", "etudes", "Taillardat, Images (OCR)"),
    (r"OCR local/Taillardat 1967, Suetone", "lexiques", "Taillardat, Suétone Περὶ βλασφημιῶν/παιδιῶν (OCR)"),
    (r"OCR local/Blanc-Taillardat 1986, Thesmophories", "etudes", "Blanc–Taillardat 1986, Thesm. 366 (OCR)"),
    (r"OCR local/Taillardat 1995, Ranae 249", "etudes", "Taillardat 1995, Ran. 249 (OCR)"),
    (r"OCR local/Willems 1919, Aristophane Tome I\b", "editions", "Willems 1919, Aristophane I (OCR)"),
    (r"OCR local/Willems 1919, Aristophane Tome II\b", "editions", "Willems 1919, Aristophane II (OCR)"),
    (r"OCR local/Willems 1919, Aristophane Tome III\b", "editions", "Willems 1919, Aristophane III (OCR)"),
    (r"OCR local/Willems 1908, Notes Thesmophories", "etudes", "Willems 1908, Notes Thesm. & Ploutos (OCR)"),
    (r"OCR local/Willems 1897-1907, Notes sur Aristophane", "etudes", "Willems 1897–1907, Notes sur Aristophane (OCR)"),
    (r"OCR local/Aristophane_Thesmophories_v\.366", None, ""),  # doublon de Blanc-Taillardat 1986
    (r"OCR local/Boissonade 1826", "editions", "Boissonade 1826 (OCR)"),
    (r"OCR local/Tragicorum Graecorum Fragmenta, Volume 5", "fragments", "TrGF 5 (Kannicht, OCR)"),
    (r"OCR local/Prato 2001, Le donne alle Tesmoforie", "editions", "Prato 2001 (OCR)"),
    (r"OCR local/Bentley, Emendationes ineditae Thesmophoriazusas", "editions", "Bentley, Emend. Thesm. (OCR)"),
    (r"OCR local/Hermann, Recension Enger Thesmophoriazusae", "etudes", "Hermann, Rec. Enger Thesm. (OCR)"),
    (r"OCR local/Goossens 1941, PSI 1194 Thesmophories", "papyrus", "Goossens 1941, PSI 1194 (OCR)"),
    (r"OCR local/Giacomoni 1999, Thesm\. 466 sq", "etudes", "Giacomoni 1999, Thesm. 466 (OCR)"),
    (r"OCR local/Sansone, Thesm\. 148", "etudes", "Sansone 1987, Thesm. 148 (OCR)"),
    (r"OCR local/Viketos 1989, Thesm\. 148-152", "etudes", "Viketos 1989, Thesm. 148-152 (OCR)"),
    (r"OCR local/Box 1964, Thesm\. 450-451", "etudes", "Box 1964, Thesm. 450-451 (OCR)"),
    (r"OCR local/Campbell, Thesm\. 855-857", "etudes", "Campbell 1949, Thesm. 855-857 (OCR)"),
    (r"OCR local/Hartwig 2009, Thesm\. 942", "etudes", "Hartwig 2009, Thesm. 942 (OCR)"),
    (r"OCR local/Wycherley 1959, Thesm\. 986", "etudes", "Wycherley 1959, Thesm. 986 (OCR)"),
    (r"OCR local/Miller, Parabase Thesmophories", "etudes", "Miller, Parabase Thesm. (OCR)"),
    (r"OCR local/Blomberg 1992, Chelidon", "etudes", "Blomberg 1992, Chelidon (OCR)"),
    (r"OCR local/Bobrick 1997, Thesmophoriazusae", "etudes", "Bobrick 1997, Thesm. (OCR)"),
    (r"Lexiques/Hesychius/Hesychius Latte-Cuningham complet", None, ""),  # couche texte brouillée
    (r"Lexiques/Hesychius/Latte_I_alpha-delta", "lexiques", "Hsch. (Latte) I", "hesychius:I"),
    (r"Lexiques/Hesychius/01 Latte Alpha - Delta", "lexiques", "Hsch. (Latte) I", "hesychius:I"),
    (r"Lexiques/Hesychius/Hesychii Alexandrini Lexicon, Volumen II", "lexiques", "Hsch. (Latte) II", "hesychius:II"),
    (r"Lexiques/Hesychius/Hansen_III_pi-sigma", "lexiques", "Hsch. (Hansen) III", "hesychius:III"),
    (r"Lexiques/Hesychius/03 Latte Pi - Sigma", "lexiques", "Hsch. (Hansen) III", "hesychius:III"),
    (r"Lexiques/Hesychius/04 Latte Tau", "lexiques", "Hsch. (Hansen–Cunningham) IV", "hesychius:IV"),
    (r"Lexiques/Photius/Photii Patriarchae Lexicon A-D", "lexiques", "Phot. (Theodoridis) I"),
    (r"Lexiques/Photius/.*Vol\. 2\. E - M", "lexiques", "Phot. (Theodoridis) II"),
    (r"Lexiques/Photius/.*N - Phi", "lexiques", "Phot. (Theodoridis) III"),
    (r"Lexiques/Photius/.*Porson", "lexiques", "Phot. (Porson) π–ω"),
    (r"Lexiques/Souda/01 Alpha", "lexiques", "Sud. (Adler) I"),
    (r"Lexiques/Souda/Suidae Lexicon, Pars II", "lexiques", "Sud. (Adler) II"),
    (r"Lexiques/Souda/Adler A\., Suidae Lexicon 3", "lexiques", "Sud. (Adler) III"),
    (r"Lexiques/Souda/04 Pi", "lexiques", "Sud. (Adler) IV"),
    (r"Lexiques/Pollux/Libres I - V", "lexiques", "Poll. (Bethe) I"),
    (r"Lexiques/Pollux/Libres Vi - X", "lexiques", "Poll. (Bethe) II"),
    (r"Lexiques/Proverbes/Corpus paroemiographorum", "paremiographes", "CPG (Leutsch–Schneidewin)"),
    (r"Proverbes/Paroemiographi graeci Gaisford", "paremiographes", "Gaisford, Paroem. (PDF)"),
    (r"Proverbes/.*Tosi.*\.txt$", "paremiographes", "Tosi, Dict. des sentences"),
    (r"Proverbes/De_usu_proverbiorum", "paremiographes", "De usu proverbiorum apud Ar."),
    (r"Proverbes/De_proverbiis_aliisque", "paremiographes", "Bauck, De proverbiis Ar."),
    (r"Lexiques/Zonarae lexicon ed\. Tittmann/(\d)\.pdf", "lexiques", "Zonar. (Tittmann) {1}"),
    (r"Lexiques/Synagoge/", "lexiques", "Synag. (Cunningham)"),
    (r"Lexiques/Harpocration/.*Keaney", "lexiques", "Harp. (Keaney)"),
    (r"Lexiques/Athénée/Athenaei", "auteurs", "Ath. (Kaibel, PDF)"),
    (r"Untersuchungen zu den Attizistischen", "lexiques", "Erbse, Attiz. Lexika"),
    (r"Lexiques/Moeris/", "lexiques", "Moer. (Hansen)"),
    (r"Phrynichos Ekloge", "lexiques", "Phryn. (Fischer)"),
    (r"rutherford 1881", "lexiques", "Phryn. (Rutherford)"),
    (r"Lexica Segueriana", "lexiques", "Lex. Seg. (PDF)"),
    (r"Etymologicum magnum/.*Lasserre", "lexiques", "Et. Gen. (Lasserre–Livadaras)"),
    (r"Sturzius 1818", "lexiques", "Et. Gud. (Sturz)"),
    (r"Poetae Comici Graeci & testimonia & fragmenta/Kock (\d)", "fragments", "Kock {1} (PDF)"),
    (r"Poetae Comici Graeci & testimonia & fragmenta/Meineke (\d) (\d)", "fragments", "Meineke {1}.{2} (PDF)"),
    (r"Poetae Comici.*Vol\. 1 Comoedia Dorica", "fragments", "PCG I"),
    (r"Poetae comici Graeci Agathenor", "fragments", "PCG II"),
    (r"Aristophanes-Testimonia-Et-Fragmenta\.pdf", "fragments", "PCG III.2"),
    (r"Poetae Comici.*Volumen IV", "fragments", "PCG IV"),
    (r"Poetae Comici.*Volumen V", "fragments", "PCG V"),
    (r"Menander\. Testimonia", "fragments", "PCG VI.2"),
    (r"Poetae comici Graeci VII", "fragments", "PCG VII"),
    (r"Supplementum comicum", "fragments", "Suppl. com. (Demiańczuk)"),
    (r"Tragicorum Graecorum Fragmenta, Vol(?:ume|\.)\s*(\d)", "fragments", "TrGF {1}"),
    (r"Scholies/Scholia in Aristophanem, Pars II, Fasc\. III", "scholies", "Σ Ar. Av. (Holwerda)"),
    (r"Scholies/Scholia in Aristophanem, Pars III, Fasc\. 1b", "scholies", "Σ rec. Ar. Ran. (Chantry)"),
    (r"Scholies/Scholia in Aristophanem, Pars III, Fasc\. IVa", "scholies", "Σ vet. Ar. Plut. (Chantry)"),
    (r"Scholies/Scholia in Aristophanem, Pars III, Fasc\. IVb", "scholies", "Σ rec. Ar. Plut. (Chantry)"),
    (r"Scholies/Scholia recentiora in Aristophanis Nubes", "scholies", "Σ rec. Ar. Nub. (Koster)"),
    (r"Eustathe de Thessalonique/.*Odysseam\. Vol\. 1", "auteurs", "Eust. Od. (Stallbaum) I"),
    (r"Eustathe de Thessalonique/.*Odysseam, vol\. 2", "auteurs", "Eust. Od. (Stallbaum) II"),
    (r"Eustathe de Thessalonique/Iliade (\d+ ?- ?\d+) ?Eustathii archiepiscopi", "auteurs", "Eust. Il. (van der Valk) {1}"),
    (r"Eustathe de Thessalonique/Iliade 5-9Commentarii", "auteurs", "Eust. Il. (van der Valk) 5-9"),
    # PDF image sans couche texte ou OCR brouillé, remplacés par leur version océrisée (OCR local/)
    (r"Aristophane/Commedie by Aristofane, Giuseppe Mastromarco", None, ""),
    (r"(?:Aristophane_)?Thesmophories_v\.366\.pdf$", None, ""),
    (r"Aristophane/Les images dAristophane  études de langue et de style", None, ""),
    (r"Aristophane/v 249 Taillardat Collectanea_Philologica", None, ""),
    (r"Aristophane/Thesmophories/notessuraristoph00 Willems\.pdf$", None, ""),
    (r"Aristophane/Willems/Aristophanes Aristophane  v [123]", None, ""),
    (r"Aristophane/Willems/.*ROC hellenike", None, ""),
    (r"Aristophane/Willems/Note vers 1341 Guêpes\.pdf$", None, ""),
    (r"Grec/Taillardat/Les images dAristophane  ROC\.pdf$", None, ""),
    (r"Grec/Taillardat/Suétone.*ROC gImagereader\.pdf$", None, ""),
    (r"Aristophane/Thesmophories/Prato LeDonAllTes\.pdf$", None, ""),
    (r"Aristophane/emendations thesmophories valpy barker", None, ""),
    (r"Aristophane/Thesmophories/Godofredi Hermanni Opuscula", None, ""),
    (r"Aristophane/Thesmophories/Notes sur quelques papyrus littéraires PSI1194", None, ""),
    (r"Aristophane/Thesmophories/thesm 466 sq giacomoni1999\.pdf$", None, ""),
    (r"Aristophane/thesmophories 148", None, ""),
    (r"Aristophane/Aristophanes_Thesmophoriazusae_148\.pdf$", None, ""),
    (r"Aristophane/Thesmophories 148-152 4476703\.pdf$", None, ""),
    (r"Aristophane/thesmophories 450\.pdf$", None, ""),
    (r"Aristophane/thesmophories 855 ", None, ""),
    (r"Aristophane/thesmophories 942 ", None, ""),
    (r"Aristophane/thesmophories 986 ", None, ""),
    (r"Aristophane/parabase (?:des )?thesmophories", None, ""),
    (r"Aristophane/Thesmophories/The meaning of χελιδών", None, ""),
    (r"Aristophane/Thesmophories/The City as Comedy", None, ""),
    (r"Aristophane/(?:Thesmophories/)?Aristophanes(?:-Thesmophoriazusae-\.pdf$| Thesmophoriazusae by Colin Austin)", None, ""),  # doublon grc=0 ; Austin-Olson propre est dans ThesmoBiblio/
]


def md5(chemin):
    h = hashlib.md5()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def sigle_etude(chemin):
    """Sigle lisible d'un fichier sans règle : nom du fichier, sans les mentions parasites."""
    n = Path(chemin).stem
    n = re.sub(r"\s*\(z-lib\.org\)|\s*\(BookLid\.org\)|\s*\(\d\)$", "", n)
    n = re.sub(r"[_\s]+", " ", n).strip()
    return n[:60]


def regle_de(chemin):
    for r in REGLES:
        m = re.search(r[0], chemin)
        if m:
            s = r[2].format(None, *m.groups()) if m.groups() else r[2]
            return r[1], s, (r[3] if len(r) > 3 else "couche")
    return None


def main():
    sel = json.load(open(DRIVE / "selection.json", encoding="utf-8"))
    racine = DRIVE / "fichiers"
    lignes, vus = [], set()
    # 1. ouvrages attendus (sélection du chantier Drive)
    for x in sel:
        chemin = x["path"]
        if chemin.startswith("Mon Drive/"):
            chemin = chemin[len("Mon Drive/"):]
        if not re.search(r"\.(pdf|txt)$", chemin, re.I):
            continue
        r = regle_de(chemin)
        if r and r[0]:
            present = (racine / chemin).exists()
            desc = x.get("reason", "").split(" (doublons")[0]
            lignes.append([chemin, r[0], r[1], desc, "oui" if present else "non", r[2]])
            vus.add(chemin)
    # 2. tout ce qui est réellement présent
    presents = []
    for dp, _, fn in os.walk(racine):
        for f in fn:
            presents.append(os.path.relpath(os.path.join(dp, f), racine))
    # les fichiers reconnus par une règle d'abord : entre doublons exacts (même MD5), c'est leur
    # exemplaire qui est gardé (sinon une copie au nom du Drive, classée « études », l'évincerait)
    presents.sort(key=lambda c: (regle_de(c) is None, c))
    empreintes = {}
    for l in lignes:
        if l[4] == "oui":
            empreintes[md5(racine / l[0])] = l[0]
    for chemin in presents:
        suffixe = Path(chemin).suffix.lower()
        if chemin in vus or suffixe not in (".pdf", ".epub", ".txt") or EXCLUS.search("/" + chemin):
            continue
        if suffixe == ".txt" and any((racine / chemin).with_suffix(e).exists() for e in (".pdf", ".PDF")):
            continue   # texte extrait d'un PDF voisin
        r = regle_de(chemin)
        if r and not r[0]:
            continue
        e = md5(racine / chemin)
        if e in empreintes:
            continue
        empreintes[e] = chemin
        cat, sigle, trait = r or ("etudes", sigle_etude(chemin), "couche")
        lignes.append([chemin, cat, sigle, "", "oui", trait])
    # 3. doublons exacts parmi la sélection (Hsch. III en deux exemplaires…)
    garde, deja = [], set()
    for l in lignes:
        if l[4] == "oui":
            e = md5(racine / l[0])
            if e in deja:
                continue
            deja.add(e)
        garde.append(l)
    SORTIE.parent.mkdir(parents=True, exist_ok=True)
    with open(SORTIE, "w", encoding="utf-8") as f:
        f.write("chemin\tcategorie\tsigle\tdescription\tpresent\ttraitement\n")
        for l in garde:
            f.write("\t".join(c.replace("\t", " ") for c in l) + "\n")
    n = sum(1 for l in garde if l[4] == "oui")
    print(f"{len(garde)} fichiers retenus, dont {n} présents → {SORTIE}")


if __name__ == "__main__":
    main()
