#!/usr/bin/env python3
"""Compose les trois index de l'édition (gloses d'Hésychius, proverbes et sentences, images) à partir des données.

    python3 outils/index/composer_index.py            → edition/index/{hesychius,proverbes,images}.tex

Données : edition/donnees/index_hesychius.tsv, index_hesychius_annexe.tsv, index_proverbes.tsv, index_images.tsv
(une ligne par entrée ; listes séparées par « | »). Les renvois se font au VERS : les index ne dépendent pas de la
mise en page. Les colonnes vides sont permises. Rien n'est écrit à la main dans les fichiers .tex produits."""
import csv, os, re, sys, unicodedata
from collections import OrderedDict

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DOM = ['ciel et saisons', 'eau et navigation', 'feu et lumière', 'animaux', 'plantes et jardins', 'corps et vêtement', 'cuisine et table',
       'métiers et outils', 'guerre et chasse', 'cité et tribunal', 'religion et magie', 'musique et théâtre', 'amour et sexe', 'jeux et voyages']


def lis(nom):
    p = f'{R}/edition/donnees/{nom}.tsv'
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf8') as f:
        return [{k: (v or '').strip() for k, v in r.items()} for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE)]


def t(s):
    """texte → LaTeX"""
    s = unicodedata.normalize('NFC', s)
    # Préserver les guillemets simples ‘…’ avant de convertir les apostrophes d'élision en coronis ᾽
    s = re.sub(r'‘([^‘’]+)’', lambda m: '‘' + re.sub(r"(?<=[α-ωά-ώἀ-ῼ])['’ʼ]", '᾽', m.group(1)) + '\x00', s)
    s = re.sub(r"(?<=[α-ωά-ώἀ-ῼ])['’ʼ]", '᾽', s)
    s = s.replace('\x00', '’')
    s = re.sub(r'([&%#_$])', r'\\\1', s)
    s = re.sub(r'\*([^*]+)\*', r'\\textit{\1}', s)
    s = s.replace('« ', '«~').replace(' »', '~»')
    return re.sub(r'(?<=\b[pnvt]\.) (?=\d)', '~', s).replace('§ ', '§~').replace('n° ', 'n°~')


def nu(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    return re.sub(r'[^α-ωa-z ]', '', s).strip()


def cap(s):
    """majuscule initiale d'une réserve française (jamais sur un sigle ou un mot grec)"""
    return s[:1].upper() + s[1:] if s[:1].isascii() and s[:1].islower() else s


def renvois(s):
    """où le lieu est discuté ; « par. » n'est pas imprimé : toutes les entrées sont aux loci paralleli"""
    return t(', '.join(x for x in liste(s) if not x.startswith('par.')))


def vers(v):
    m = re.search(r'\d+', v)
    return int(m[0]) if m else 0


def glose(g):
    return re.sub(r'^([α-ω]{1,2}) (\d[^\s]*)$', r'\1~\2', g)


def liste(s):
    return [x.strip() for x in s.split('|') if x.strip()]


def ecris(nom, L):
    d = f'{R}/edition/index'
    os.makedirs(d, exist_ok=True)
    open(f'{d}/{nom}.tex', 'w', encoding='utf8').write('% composé par outils/index/composer_index.py : ne pas modifier à la main\n' + '\n'.join(L) + '\n')


def hesychius():
    E = sorted(lis('index_hesychius'), key=lambda r: (vers(r['vers']), -int(r['rang'] or 1), r['glose']))
    if not E:
        return 0
    L, prec = [], None
    for r in E:
        v = r['vers'] if r['vers'] != prec else ''
        prec = r['vers']
        loc = f"{r['tome']}~{r['page']}" if r.get('tome') else ''
        q = cap(t(r['reserve']).rstrip('.'))
        orig = ''.join(f'\\IndO{{{o}}}' for o in liste(r['origines']) if o in ('C', 'L', 'S'))
        L.append(f"\\IndHsch{{{r['vers'] if v else ''}}}{{{t(r['mot'])}}}{{{r['rang']}}}{{{glose(r['glose'])}}}{{{loc}}}{{{t(r['extrait']) if r['extrait'] else ''}}}{{{t(r['apport'])}}}{{{renvois(r['traite'])}}}{{{orig}}}{{{q}}}")
    ecris('hesychius', L)
    # seconde entrée : par glose, dans l'ordre du lexique
    A = OrderedDict()
    for r in sorted(E, key=lambda r: (r['glose'][0], int(re.search(r'\d+', r['glose'])[0]), vers(r['vers']))):
        a = A.setdefault(r['glose'], [r.get('lemme') or r['extrait'].split('·')[0], []])
        a[1].append(r['vers'])
    M, let = [], None
    for g, (lem, V) in A.items():
        if g[0] != let:
            let = g[0]
            M.append(f'\\IndLettre{{{let.upper()}}}')
        mots = re.split(r'[·.,]', lem.strip(' ·.,'))[0].split()
        lem = ' '.join(mots[:3]) + (' …' if len(mots) > 3 else '')
        M.append(f"\\IndGlose{{{glose(g)}}}{{{t(lem)}}}{{{', '.join(OrderedDict.fromkeys(V))}}}")
    ecris('hesychius_gloses', M)
    X = lis('index_hesychius_annexe')
    ecris('hesychius_annexe', [f"\\IndGlose{{{glose(r['glose'])}}}{{{t(r['extrait'])}}}{{{t(r['fragment'])}}}" for r in X])
    return len(E)


def proverbes():
    E = lis('index_proverbes')
    P = OrderedDict()
    for r in E:
        P.setdefault(r['vedette'], []).append(r)
    grec = lambda v: bool(re.search(r'[α-ωά-ώἀ-ῼ]', v))
    L, sep = [], False
    for ved, G in sorted(P.items(), key=lambda x: (not grec(x[0]), nu(x[0]))):
        if not grec(ved) and not sep:
            sep = True
            L.append('\\IndSep')
        r = G[0]
        ref = ' ; '.join(t(x) for k in ('paremio', 'lexiques', 'modernes') for x in liste(r[k]))
        occ = ' ; '.join(f"\\IndV{{{g['vers']}}} {t(g['texte'])} (\\textit{{{t(g['statut'])}}}{', ' + renvois(g['traite']) if renvois(g['traite']) else ''})" for g in sorted(G, key=lambda g: vers(g['vers'])))
        L.append(f"\\IndProv{{{t(ved)}}}{{{t(r['sens'])}}}{{{ref}}}{{{occ}}}{{{'1' if r['circulaire'] in ('1', 'oui', 'true', 'True') else ''}}}{{{cap(t(r['reserve']).rstrip('.'))}}}")
    ecris('proverbes', L)
    return len(P)


def images():
    E = lis('index_images')
    L, n = [], 0
    for d in DOM + sorted({r['domaine'] for r in E} - set(DOM)):
        G = OrderedDict()
        for r in E:
            if r['domaine'] == d:
                G.setdefault(r['image'], []).append(r)
        if not G:
            continue
        L.append(f'\\IndDom{{{t(d[0].upper() + d[1:])}}}')
        for im, O in sorted(G.items(), key=lambda x: nu(x[0]) or x[0]):
            r = O[0]
            n += 1
            ref = ' ; '.join(x for x in ['Taillardat ' + t(r['taillardat']) if r['taillardat'] else '', 'Henderson ' + t(r['henderson']) if r['henderson'] else ''] + [t(x) for x in liste(r['autres'])] if x)
            occ = ' ; '.join(f"\\IndV{{{g['vers']}}} {t(g['grec'])}" + (f" ({renvois(g['traite'])})" if renvois(g['traite']) else '') for g in sorted(O, key=lambda g: vers(g['vers'])))
            L.append(f"\\IndImg{{{t(im)}}}{{{occ}}}{{{ref}}}{{{t(r['nature'])}}}{{{cap(t(r['reserve']).rstrip('.'))}}}")
    ecris('images', L)
    return n


if __name__ == '__main__':
    print('gloses', hesychius(), '; proverbes', proverbes(), '; images', images())
