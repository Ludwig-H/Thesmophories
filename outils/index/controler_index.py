#!/usr/bin/env python3
"""Contrôle les données des trois index (edition/donnees/index_*.tsv).

    python3 outils/index/controler_index.py
    python3 outils/index/controler_index.py --strict-par

Hésychius : la glose existe, le tome et la page sont ceux de l'édition, chaque morceau de l'extrait (entre « … ») est
mot pour mot dans le texte du lexique, le mot est dans le vers imprimé. Proverbes et images : le mot grec est dans le vers
imprimé, la vedette n'est pas en double, les renvois « crit. », « comm. », « app. », « par. » existent ; pour « par. »,
le script vérifie aussi la présence effective de la glose Hésychius ou de la référence/lemme correspondant dans
edition/folios/<folio>/paralleles.tex (avertissements informatifs par défaut, erreurs bloquantes avec --strict-par).
Le lexique décodé (.sources/corpus/hesychius/gloses.jsonl.gz) n'est pas versionné : sans lui, ces contrôles sont sautés."""
import argparse
import collections
import csv
import glob
import gzip
import json
import os
import re
import sys
import unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

MOTS_VIDES_GR = {
    'και', 'του', 'την', 'των', 'τοισ', 'ταισ', 'τον', 'τησ', 'τουσ', 'τασ',
    'αλλ', 'αλλα', 'γαρ', 'μεν', 'ουν', 'ουκ', 'ουδ', 'μηδ', 'ωσπερ', 'αν',
    'ει', 'εν', 'εκ', 'εξ', 'επι', 'προσ', 'υπο', 'περι', 'κατα', 'δια',
    'μετα', 'παρα', 'ωσ', 'ου', 'μη', 'τι', 'τιν', 'τισ', 'οτι', 'δε', 'τε',
    'γε', 'δη', 'μου', 'μοι', 'με', 'σου', 'σοι', 'σε', 'ην', 'εγω', 'συ',
    'νυν', 'ειτ', 'ειτα', 'τοδ', 'τοδι', 'εχεισ', 'εχει', 'ανω', 'κατω',
    'μαλ', 'μαλα', 'γουν', 'εστι', 'εστιν', 'ειναι', 'αυτοσ', 'αυτη',
    'αυτον', 'ουτοσ', 'ταυτα', 'τουτο', 'μεγα', 'πολυ', 'πρωτον',
    'οταν', 'τοινυν', 'απαντα', 'παντα', 'παντωσ', 'επει', 'επειδη',
    'ουτω', 'ουτωσ', 'ωστε', 'μητε', 'ουτε', 'οστις', 'ηδη', 'πολλα',
    'πολλων', 'τινα', 'τινεσ', 'αυτων', 'αυτοισ', 'τουτων', 'ταυτην',
    'εκεινοσ', 'εκεινη',
}

ROMAIN_CHILIAS = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5}
ROMAIN_CENTURIA = {
    'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5,
    'vi': 6, 'vii': 7, 'viii': 8, 'ix': 9, 'x': 10,
}

PAREMIO_MARQUEUR_RX = re.compile(
    r'\b(?:Zen(?:ob)?|Diogen(?:ian)?|Apost(?:ol)?|Macar|Greg\.?\s*Cypr|App\.?\s*Prov|Mant\.?\s*Prov|'
    r'Prov\.?\s*(?:Alex|Bodl|Coisl)|Erasm|Érasm|Tosi)\b|παροιμ',
    re.I,
)

# Frontière de clause : empêche un renvoi de déborder sur une autorité suivante dans la même entrée \lp
AUTRE_AUTORITE_RX = re.compile(
    r';|\n|\b(?:cf|Suid|Sud|Phot|Hsch|Synag|Zonar|EM|Et\.\s*(?:Sym|Gen|Gud)|'
    r'Poll|Eust|Phryn|Ael\.\s*Dion|Zen(?:ob)?|Diogen(?:ian)?|Apost(?:ol)?|Macar|'
    r'Greg\.?\s*(?:Cypr|Cor)|App\.?\s*Prov|Mant\.?\s*Prov|Plu|Prov\.?\s*(?:Alex|Bodl|Coisl)|'
    r'Erasm|Érasme?|Tosi|Ar|Eur|Soph|Aesch|Hom|Pl|Luc|Ath|D\.L|LB|BL)(?:\.|\b)',
)

AUTH_ALIASES = {
    'Suid': r'(?:Suid|Sud)',
    'Sud': r'(?:Suid|Sud)',
    'Diogenian': r'Diogen(?:ian)?',
    'Diogen': r'Diogen(?:ian)?',
    'Zen': r'Zen(?:ob)?',
    'Zenob': r'Zen(?:ob)?',
    'Apostol': r'Apost(?:ol)?',
    'Apost': r'Apost(?:ol)?',
}

INTERNE_RX = re.compile(
    r'ARBITRAGES_OUVERTS|CONVENTIONS\.md|testimonia\.md|\.(?:md|tsv|json|xml)\b|'
    r'collecte\s+f\d|la collecte\b|dossier des parallèles|\bde 2023\b|cliché ne tranche|l[\'’]auteur\b',
    re.I,
)


def nu(s):
    s = ''.join(
        c for c in unicodedata.normalize('NFD', s.lower())
        if not unicodedata.combining(c)
    ).replace('ς', 'σ')
    return re.sub(r'[^α-ωa-z0-9]', '', s)


def norm_tex(s):
    s = re.sub(r'\\textsuperscript\{b\}', 'ᵇ', s)
    for _ in range(3):
        prev = s
        s = re.sub(
            r'\\(?:textit|emph|textsc|textrm|grec|italique|latin|francais)\{([^{}]*)\}',
            r'\1',
            s,
        )
        if s == prev:
            break
    s = s.replace('~', ' ').replace('\\,', ' ').replace('--', '–').replace('\u00a0', ' ')
    return re.sub(r'\s+', ' ', s)


def expand_abbreviated_end(a, b_str):
    """Développe une borne abrégée (ex. 4331–2 → 4332) sans déborder si b_str est malformé."""
    b = int(b_str)
    a_str = str(a)
    if b < a and len(b_str) < len(a_str):
        b = int(a_str[:len(a_str) - len(b_str)] + b_str)
    return b


def lis(nom, racine=R):
    p = f'{racine}/edition/donnees/{nom}.tsv'
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf8') as f:
        lignes = (ligne for ligne in f if not ligne.startswith('#'))
        reader = csv.DictReader(lignes, delimiter='\t', quoting=csv.QUOTE_NONE)
        return [{k: (v or '').strip() for k, v in r.items()} for r in reader]


def plage(v):
    out = []
    for a_str, b_str in re.findall(r'(\d+)(?:\s*[–-]\s*(\d+))?', v):
        a = int(a_str)
        if b_str:
            b = expand_abbreviated_end(a, b_str)
            if b >= a:
                out.extend(range(a, min(b, a + 60) + 1))
            else:
                out.append(a)
        else:
            out.append(a)
    return out


def vers_entete(entete):
    t = re.sub(r'\\[a-zA-Z]+|[{}]', '', entete)
    pat = (
        r'\s*(?:(?:post|ante)\s+)?\[?\d+[a-z]?\]?(?:\s*[–-]+\s*\[?\d+[a-z]?\]?)?'
        r'(?:\s*(?:,|/|\bet\b)\s*\[?\d+[a-z]?\]?(?:\s*[–-]+\s*\[?\d+[a-z]?\]?)?)*'
    )
    mm = re.match(pat, t)
    return set(plage(mm[0].replace('--', '–'))) if mm else set()


def parse_lp_entries(text):
    """Extrait toutes les entrées \\lp{en-tête}{corps} en gérant les accolades imbriquées et les commentaires %."""
    res = []
    i, n = 0, len(text)

    def lis_accolade(pos):
        depth, j = 0, pos
        while j < n:
            ch = text[j]
            if ch == '\\' and j + 1 < n:
                j += 2
                continue
            if ch == '%':
                nl = text.find('\n', j)
                j = n if nl == -1 else nl + 1
                continue
            if ch == '{':
                depth += 1
            elif ch == '}':
                depth -= 1
                if depth == 0:
                    return text[pos + 1:j], j + 1
            j += 1
        return text[pos + 1:], n

    while True:
        m = re.search(r'(?m)^[ \t]*\\lp\{', text[i:])
        if not m:
            break
        p = i + m.end() - 1
        hdr, p = lis_accolade(p)
        while p < n and text[p] in ' \t\r\n':
            p += 1
        body = ''
        if p < n and text[p] == '{':
            body, p = lis_accolade(p)
        res.append((hdr, body))
        i = p
    return res


def extract_hsch_refs(text):
    """Extrait les gloses Hésychius citées (gère ~, plages α 121–122 / π 4331–2 / α 121a–b, sous-lettres, listes)."""
    t = norm_tex(text)
    refs = set()
    item_rx = re.compile(
        r'\s*(?:([α-ω])\s*)?(\d+)([a-z]?)'
        r'(?:\s*[–-]\s*(?:([α-ω])\s*)?(?:(\d+)([a-z]?)|([a-z])(?![a-zA-Zα-ωΑ-Ω])))?'
    )
    sep_rx = re.compile(r'\s*(?:[,;/]|\bet\b)\s*')

    for m in re.finditer(r'\bHsch\.', t):
        pos = m.end()
        cur_let = None
        first = True
        while pos < len(t):
            if not first:
                ms = sep_rx.match(t, pos)
                if not ms:
                    break
                pos = ms.end()
            mt = item_rx.match(t, pos)
            if not mt:
                break
            let = mt.group(1) or cur_let
            if not let:
                break
            # Premier élément après Hsch. : exige une lettre grecque minuscule explicite
            if first and not mt.group(1):
                break
            # Évite d'absorber un mot grec (deux lettres ou plus) ou une autre autorité
            if mt.group(1):
                end_let = mt.start(1) + 1
                if end_let < len(t) and re.match(r'[α-ωΑ-Ω]', t[end_let]):
                    break
            cur_let = let
            a = int(mt.group(2))
            suf_a = mt.group(3)
            refs.add(f'{let} {a}{suf_a}')
            refs.add(f'{let} {a}')
            if mt.group(5):
                let2 = mt.group(4) or let
                b_str = mt.group(5)
                suf_b = mt.group(6)
                b = expand_abbreviated_end(a, b_str) if let2 == let else int(b_str)
                if let2 == let and 0 <= b - a <= 50:
                    for k in range(a, b + 1):
                        refs.add(f'{let} {k}')
                    if suf_b:
                        refs.add(f'{let} {b}{suf_b}')
                else:
                    refs.add(f'{let2} {b}{suf_b}')
                    refs.add(f'{let2} {b}')
                cur_let = let2
            elif mt.group(7) and suf_a and ord(suf_a) <= ord(mt.group(7)):
                for code in range(ord(suf_a), ord(mt.group(7)) + 1):
                    refs.add(f'{let} {a}{chr(code)}')
            pos = mt.end()
            first = False
    return refs


def _tronquer_clause(text, start, max_len=60):
    """Retourne la tranche locale après une autorité, arrêtée avant la prochaine autorité."""
    seg = text[start:start + max_len]
    m_stop = AUTRE_AUTORITE_RX.search(seg)
    return seg[:m_stop.start()] if m_stop else seg


def extract_erasm_nums(text):
    """Extrait les numéros d'Adages d'Érasme (n° séquentiel, listes, ou Chilias.Centuria.Numéro arabe/romain)."""
    t = norm_tex(text)
    nums = set()
    erasm_rx = re.compile(r'\b(?:Erasm\.?(?:\s+Adag\.?)?|Érasme,?\s*Ad(?:ag)?\.?)\s*')
    triple_rx = re.compile(
        r'\b([1-5]|I{1,3}|IV|V)\s*[.\s]\s*(\d{1,2}|viii|vii|iii|vi|iv|ii|ix|i|v|x)\s*[.\s]\s*(\d{1,3})\b',
        re.I,
    )
    seq_rx = re.compile(
        r'(?:^|[,/(]\s*|n[°o]\.?\s*|\bet\s+)(\d{1,4})(?!\s*\.\s*\d)\b'
    )

    for m in erasm_rx.finditer(t):
        seg = _tronquer_clause(t, m.end(), max_len=55)
        spans = []
        for cm in triple_rx.finditer(seg):
            ch_raw = cm.group(1).upper()
            cent_raw = cm.group(2).lower()
            num = int(cm.group(3))
            ch = ROMAIN_CHILIAS.get(ch_raw) if ch_raw in ROMAIN_CHILIAS else int(ch_raw)
            cent = ROMAIN_CENTURIA.get(cent_raw) if cent_raw in ROMAIN_CENTURIA else int(cent_raw)
            if 1 <= cent <= 10 and 1 <= num <= 100:
                nums.add((ch - 1) * 1000 + (cent - 1) * 100 + num)
                spans.append(cm.span())
        # Retire les triples déjà décodés pour ne pas relire leurs composantes en séquentiel
        rest_seg = seg
        for s_lo, s_hi in reversed(spans):
            rest_seg = rest_seg[:s_lo] + ' ' + rest_seg[s_hi:]
        for nm in seq_rx.finditer(rest_seg):
            nums.add(int(nm.group(1)))
    return nums


def _auth_pattern(words):
    parts = [AUTH_ALIASES.get(w, re.escape(w)) for w in words]
    return r'\.?\s*'.join(parts)


def ref_dans_paralleles(item, text_norm, hsch_refs=None, erasm_nums=None):
    """Vérifie si une référence (parémiographe, lexique, Érasme, Tosi) apparaît dans text_norm."""
    item = item.strip()
    if not item:
        return False

    m_hsch = re.match(r'Hsch\.\s*(.+)$', item)
    if m_hsch:
        refs = hsch_refs if hsch_refs is not None else extract_hsch_refs(text_norm)
        cible_g = norm_tex(m_hsch.group(1)).strip()
        return cible_g in refs or any(g in refs for g in extract_hsch_refs(item))

    m_erasm = re.match(r'(?:Erasm\.\s*Adag\.|Érasme,?\s*Ad(?:ag)?\.)\s*(\d+)', item)
    if m_erasm:
        nums = erasm_nums if erasm_nums is not None else extract_erasm_nums(text_norm)
        return int(m_erasm.group(1)) in nums

    m_tosi = re.match(r'Tosi\s*(?:§\s*|n[°o]\.?\s*)?(\d+)', item)
    if m_tosi:
        for m in re.finditer(r'\bTosi\b', text_norm):
            clause = _tronquer_clause(text_norm, m.end(), max_len=35)
            if re.search(rf'\b{m_tosi.group(1)}\b', clause):
                return True
        return False

    m_lex = re.match(r'(Phot|Suid|Sud|Synag|EM|Et\.\s*Sym|Zonar|Poll|Eust|Phryn)\.?\s*(.+)$', item)
    if m_lex:
        auth_words = [w.rstrip('.') for w in re.split(r'[\s.]+', m_lex.group(1)) if w.rstrip('.')]
        auth_pat = _auth_pattern(auth_words)
        rest = m_lex.group(2).strip()
        ml = re.match(r'(?:Σ[ᵇb]?\s*)?([α-ω]{1,2})\s*(\d+[a-z]?)', rest)
        for m in re.finditer(rf'\b{auth_pat}\.?', text_norm):
            clause = _tronquer_clause(text_norm, m.end(), max_len=40)
            if ml:
                let, num = ml.group(1), ml.group(2)
                if re.search(rf'(?<![α-ω]){re.escape(let)}\s*{re.escape(num)}(?![0-9])', clause):
                    return True
            else:
                nums = re.findall(r'\d+(?:\.\d+)?', rest)
                if nums:
                    if all(re.search(rf'\b{re.escape(n)}\b', clause) for n in nums):
                        return True
                else:
                    return True
        return False

    m_par = re.match(r'([A-Za-z.\s]+?)\s+(\d+(?:\.\d+[a-z]?)?)\b', item)
    if m_par:
        auth_words = [w.rstrip('.') for w in re.split(r'[\s.]+', m_par.group(1)) if w.rstrip('.')]
        num = m_par.group(2)
        if auth_words:
            auth_pat = _auth_pattern(auth_words)
            if '.' in num:
                a_num, b_num = num.split('.', 1)
                suffix = '' if b_num[-1].isalpha() else '[a-z]?'
                num_pat = rf'\b{re.escape(a_num)}\s*[.,]\s*{re.escape(b_num)}{suffix}\b'
            else:
                num_pat = rf'\b{re.escape(num)}[a-z]?\b'
            for m in re.finditer(rf'\b{auth_pat}\.?', text_norm):
                clause = _tronquer_clause(text_norm, m.end(), max_len=35)
                if re.search(num_pat, clause):
                    return True
        return False

    return item in text_norm


def mots_grecs_significatifs(s):
    mots = [
        nu(w) for w in re.split(r'[\s….,;·()\[\]«»/]+', s)
        if len(nu(w)) >= 4 and nu(w) not in MOTS_VIDES_GR and re.search(r'[α-ω]', nu(w))
    ]
    if not mots:
        mots = [
            nu(w) for w in re.split(r'[\s….,;·()\[\]«»/]+', s)
            if len(nu(w)) >= 2 and re.search(r'[α-ω]', nu(w))
        ]
    return mots


def verifier_par_hesychius(glose, cible_vs, lp_par, lp_folio):
    """Retourne (ok, detail) pour un renvoi par. d'une glose Hésychius."""
    entries = [e for v in cible_vs for e in lp_par.get(v, ())]
    if not entries:
        return False, 'aucune entrée \\lp trouvée'
    folios = sorted({fol for fol, _, _ in entries})
    refs = set()
    for _, _, body in entries:
        refs |= extract_hsch_refs(body)
    cibles_g = extract_hsch_refs(f'Hsch. {glose}') or {glose.strip()}
    if cibles_g & refs:
        return True, ''
    # Cherche dans le reste du ou des mêmes folios pour un diagnostic précis
    ailleurs = []
    for fol in folios:
        for hdr, body in lp_folio.get(fol, ()):
            if cibles_g & extract_hsch_refs(body):
                vs_h = sorted(vers_entete(hdr))
                if len(vs_h) > 1:
                    v_txt = f'{vs_h[0]}–{vs_h[-1]}'
                elif vs_h:
                    v_txt = str(vs_h[0])
                else:
                    v_txt = hdr[:20]
                ailleurs.append(f'{fol} par. {v_txt}')
    fol_txt = ', '.join(folios)
    if ailleurs:
        return False, f'absente de par. [{fol_txt}], présente en {", ".join(sorted(set(ailleurs)))}'
    return False, f'absente de par. [{fol_txt}]'


def verifier_par_proverbe(r, cible_vs, lp_par):
    """Retourne (ok, detail) pour un renvoi par. d'un proverbe."""
    entries = [e for v in cible_vs for e in lp_par.get(v, ())]
    if not entries:
        return False, 'aucune entrée \\lp trouvée'
    folios = sorted({fol for fol, _, _ in entries})
    text_norm = norm_tex(' ; '.join(b for _, _, b in entries))
    hsch_refs = extract_hsch_refs(text_norm)
    erasm_nums = extract_erasm_nums(text_norm)

    refs_anc = [x.strip() for c in ('paremio', 'lexiques') for x in r.get(c, '').split('|') if x.strip()]
    refs_mod = [x.strip() for x in r.get('modernes', '').split('|') if x.strip()]
    toutes = refs_anc + refs_mod

    for item in toutes:
        if ref_dans_paralleles(item, text_norm, hsch_refs=hsch_refs, erasm_nums=erasm_nums):
            return True, ''

    ved_nu = nu(r.get('vedette', ''))
    bodies_nu = nu(text_norm)
    ved_presente = bool(ved_nu) and ved_nu in bodies_nu

    # Si aucune référence antique (parémiographe/lexique) n'est listée (seuls Tosi/Érasme),
    # un témoin parémiographique antique ou la vedette exacte dans paralleles.tex suffit.
    if not refs_anc:
        mots_v = mots_grecs_significatifs(r.get('vedette', ''))
        for _, hdr, body in entries:
            bloc_nu = nu(hdr + ' ' + body)
            if ved_nu and ved_nu in bloc_nu:
                return True, ''
            if PAREMIO_MARQUEUR_RX.search(norm_tex(body)) and any(w[:min(len(w), 4)] in bloc_nu for w in mots_v):
                return True, ''

    fol_txt = ', '.join(folios)
    liste_txt = ', '.join(toutes[:5]) + ('…' if len(toutes) > 5 else '')
    suffixe = ' ; vedette présente dans paralleles.tex' if ved_presente else ''
    return False, f'aucune référence [{liste_txt}] en par. [{fol_txt}]{suffixe}'


def verifier_par_image(r, cible_vs, lp_par):
    """Retourne (ok, detail) pour un renvoi par. d'une image."""
    entries = [e for v in cible_vs for e in lp_par.get(v, ())]
    if not entries:
        return False, 'aucune entrée \\lp trouvée'
    folios = sorted({fol for fol, _, _ in entries})
    hdrs_nu = ' '.join(nu(h) for _, h, _ in entries)
    mots = mots_grecs_significatifs(r.get('grec', ''))
    if any(w in hdrs_nu for w in mots):
        return True, ''
    # Sinon, vérifie une référence explicite dans le corps des \lp
    text_norm = norm_tex(' ; '.join(b for _, _, b in entries))
    for col in ('taillardat', 'henderson', 'autres'):
        val = r.get(col, '')
        if not val:
            continue
        if col == 'taillardat' and any(re.search(rf'Taillardat[^;]*\b{n}\b', text_norm) for n in re.findall(r'\d+', val)):
            return True, ''
        if col == 'henderson' and any(re.search(rf'Henderson[^;]*\b{n}\b', text_norm) for n in re.findall(r'\d+', val)):
            return True, ''
        if col == 'autres':
            for item in re.split(r'[;|]', val):
                if ref_dans_paralleles(item.strip(), text_norm):
                    return True, ''
    fol_txt = ', '.join(folios)
    return False, f'lemme « {r.get("grec", "")[:35]} » absent des en-têtes \\lp [{fol_txt}]'


def main(argv=None):
    ap = argparse.ArgumentParser(description='Contrôle les données des trois index (edition/donnees/index_*.tsv).')
    ap.add_argument(
        '--strict-par',
        action='store_true',
        help='Traite les pointeurs par. sans glose/référence correspondante dans paralleles.tex comme des erreurs bloquantes.',
    )
    args = ap.parse_args(argv)

    vers_map = collections.defaultdict(str)
    art = collections.defaultdict(set)
    lp_par = collections.defaultdict(list)
    lp_folio = collections.defaultdict(list)

    for fpath in sorted(glob.glob(f'{R}/edition/folios/*/texte.tex')):
        n = None
        with open(fpath, encoding='utf8') as fh:
            for ligne in fh:
                m = re.match(r'\\vers(?:\[([^\]]*)\])?\{[^{}]*\}\{[^{}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}', ligne)
                if m:
                    k = re.search(r'\bn=(\d+)', m[1] or '')
                    n = int(k[1]) if k else n
                    vers_map[n] += ' ' + re.sub(r'\\[a-zA-Z]+', '', m[2])

    for fpath in sorted(glob.glob(f'{R}/edition/folios/*/*.tex')):
        nom = os.path.basename(fpath)[:-4]
        k = {'critique': 'crit.', 'commentaire': 'comm.', 'apparat': 'app.', 'paralleles': 'par.'}.get(nom)
        if not k:
            continue
        with open(fpath, encoding='utf8') as fh:
            contenu = fh.read()
        if k == 'par.':
            folio = os.path.basename(os.path.dirname(fpath))
            for hdr, body in parse_lp_entries(contenu):
                lp_folio[folio].append((hdr, body))
                vs = vers_entete(hdr)
                art['par.'] |= vs
                for v in vs:
                    lp_par[v].append((folio, hdr, body))
        else:
            for m in re.finditer(r'(?m)^\\(?:cc(?:avis)?|comm(?:avis)?|app)\{((?:[^{}]|\{[^{}]*\})*)\}', contenu):
                art[k] |= vers_entete(m[1])

    pb = collections.Counter()
    avert = collections.Counter()

    def dire(genre, *x):
        pb[genre] += 1
        print(f'{genre} :', *x)

    def dire_par(genre, *x):
        if args.strict_par:
            dire(genre, *x)
        else:
            avert[genre] += 1
            print(f'avertissement {genre} :', *x)

    def mot_dans(r, mot, ou):
        t = nu(''.join(vers_map[v] for v in plage(r['vers'])))
        for m in re.split(r'…|\.\.\.| / | ; ', mot):
            if nu(m) and re.search('[α-ω]', nu(m)) and nu(m) not in t:
                dire('mot absent du vers', ou, r['vers'], m.strip())

    def propre(r, cols, ou):
        for c in cols:
            v = r.get(c, '')
            if v and INTERNE_RX.search(v):
                dire('note interne', ou, r.get('vers', ''), f'{c}={v[:90]}')

    def renvois(r, ou, nature):
        for x in r['traite'].split('|'):
            x = x.strip()
            m = re.match(r'(crit\.|comm\.|app\.|par\.)\s*(\d.*)?$', x)
            if x and not m:
                dire('renvoi illisible', ou, r['vers'], x)
            elif x:
                cible = m[2] if m[2] else r['vers']
                vs = set(plage(cible))
                if cible and not (vs & art[m[1]]):
                    dire('renvoi sans article', ou, r['vers'], x)
                elif m[1] == 'par.' and vs:
                    if nature == 'hsch':
                        ok, detail = verifier_par_hesychius(r['glose'], vs, lp_par, lp_folio)
                        if not ok:
                            dire_par('par. sans glose Hsch.', r['vers'], r['glose'], f'({detail})')
                    elif nature == 'prov':
                        ok, detail = verifier_par_proverbe(r, vs, lp_par)
                        if not ok:
                            dire_par('par. sans référence (proverbe)', r['vers'], r['vedette'][:40], f'({detail})')
                    elif nature == 'img':
                        ok, detail = verifier_par_image(r, vs, lp_par)
                        if not ok:
                            dire_par('par. sans lemme (image)', r['vers'], r['image'][:40], f'({detail})')

    g_lex = {}
    p = f'{R}/.sources/corpus/hesychius/gloses.jsonl.gz'
    if os.path.exists(p):
        with gzip.open(p, 'rt', encoding='utf8') as gfh:
            for ligne in gfh:
                d = json.loads(ligne)
                g_lex[d['ref']] = d
    h_rows = lis('index_hesychius') + [
        dict(r, vers='', mot='', traite='', annexe=1) for r in lis('index_hesychius_annexe')
    ]
    vu = collections.Counter()
    for r in h_rows:
        g = r['glose']
        vu[(r['vers'], g)] += 1
        if g_lex:
            d = g_lex.get(g)
            if not d:
                dire('glose inconnue', g, r['vers'])
                continue
            if r.get('page') and (str(d['page']) != r['page'] or r['tome'] != d['edition'].split()[-1]):
                dire('tome ou page', g, r['tome'], r['page'], '≠', d['edition'], d['page'])
            # sans les renvois des éditeurs ni les sigles des manuscrits de Cyrille (vg3AS11Σ, gκυμ12…)
            base = re.sub(r'\S*[A-Za-z0-9]\S*|(?<!\S)Σ(?=[.,;·\s]|$)', '', re.sub(r'\([^()]*\)', '', d['texte']))
            t = nu(base)
            t2 = nu(d['texte'])
            t3 = nu(re.sub(r'\[[^\]]*\]', '', base))
            for m in re.split('…', re.sub(r'\([^()]*\)|\[[^\]]*\]', '', r['extrait'])):
                if nu(m) and nu(m) not in t and nu(m) not in t2 and nu(m) not in t3:
                    dire('extrait non conforme', g, m.strip(), '| lexique :', d['texte'][:160])
        if r['vers']:
            mot_dans(r, r['mot'], g)
            renvois(r, g, 'hsch')
        propre(r, ('lemme', 'extrait', 'apport', 'reserve'), g)
    for k, n in vu.items():
        if n > 1:
            dire('doublon', *k)

    p_rows, i_rows = lis('index_proverbes'), lis('index_images')
    for r in p_rows:
        mot_dans(r, r['texte'], r['vedette'][:30])
        renvois(r, r['vedette'][:30], 'prov')
        propre(r, ('vedette', 'sens', 'reserve'), r['vedette'][:30])
    for r in i_rows:
        mot_dans(r, r['grec'], r['image'][:30])
        renvois(r, r['image'][:30], 'img')
        propre(r, ('image', 'reserve'), r['image'][:30])

    ved = collections.defaultdict(set)
    for r in p_rows:
        ved[nu(r['vedette'])].add(r['vedette'])
    for k, s in ved.items():
        if len(s) > 1:
            dire('vedettes voisines', *s)

    bilan = f'{len(h_rows)} gloses, {len(p_rows)} proverbes, {len(i_rows)} images ; {dict(pb) or "rien à signaler"}'
    if avert:
        bilan += f' ; avertissements par. : {dict(avert)}'
    print(bilan)
    sys.exit(1 if pb else 0)


if __name__ == '__main__':
    main()
