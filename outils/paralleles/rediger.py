#!/usr/bin/env python3
"""Rédige edition/folios/fXXX/paralleles.tex à partir des collectes vérifiées (paralleles_*.json).

    python3 outils/paralleles/rediger.py f167v [f168r …]        essai (écrit dans .travail/paralleles/)
    python3 outils/paralleles/rediger.py f167v --ecrire         écrit dans l'édition

Règles (edition/CONVENTIONS.md § 4) : tout est gardé, avec sa citation ; un article par vers et lemme, dans l'ordre
du texte ; dans l'article, du plus au moins pertinent, puis par catégorie et par auteur ; citations redondantes
fondues en « idem » avec un micro-apparat des seules variantes. Aucune citation n'est recopiée à la main."""
import difflib, glob, json, os, re, sys, unicodedata
from collections import OrderedDict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from references import RANG_CAT, cle_tri, net_hsch, norm_ref, tex_ref
from renvois_internes import aligner, etendue

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def lettres(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^α-ωa-z]', '', s.replace('ς', 'σ').replace('ϲ', 'σ'))


def nettoyer(c):
    c = unicodedata.normalize('NFC', c.replace('ϲ', 'σ').replace('Ϲ', 'Σ'))
    c = re.sub(r'‘([^‘’]*)’', r'«\1»', c)
    c = re.sub(r"[᾿’ʼ']", '᾽', c)
    c = re.sub(r'(?<=[A-Za-zÀ-ÿ])᾽(?=[A-Za-zÀ-ÿ])', "'", c)
    c = re.sub(r'(?<=[\u0370-\u03ff\u1f00-\u1fff])σ(?=[^\w᾽⟨⟩\[\]†-]|$)', 'ς', c)
    c = re.sub(r'\s+', ' ', c).replace(' | ', ' — ').replace('« ', '«').replace(' »', '»').strip()
    return c.rstrip(' .,;:·')


FRANCAIS = re.compile(r"\b(le|les|des|une|dans|avec|cette|pour|sur|qui|par|aux|elles?|ils|comme|désigne|épouse|que|chez|parodié)\b", re.I)


def sans_francais(c, ref):
    """ôte des citations la prose française des dictionnaires modernes (Tosi…) ; n'y laisse que le grec et le latin"""
    if not re.match(r'Tosi|Taillardat|Otto|Willems', ref):
        return c
    out = []
    for p in re.split(r'\s*…\s*|\s+—\s+|(?=«)|\s+\(…', c):
        if p and (len(FRANCAIS.findall(p)) >= 2 or re.search(r"[A-Za-zé]+'[a-zé]|[éèêàçù]|«[A-Z][a-z]+ (les|la|le|des|de) ", p)):
            break                                   # le proverbe d'abord ; le commentaire moderne ensuite
        if p.strip():
            out.append(p.strip())
    return ' … '.join(out).rstrip(' (…')


def echap(s):
    return re.sub(r'([&%#_$])', r'\\\1', s)


def vers(v):
    v = re.sub(r'[\[\]\s]', '', str(v)).replace('-', '–')
    return v


def premier(v):
    m = re.search(r'\d+', str(v))
    return int(m[0]) if m else 0


def dernier(v):
    n = [int(x) for x in re.findall(r'\d+', str(v))]
    if not n:
        return 0
    return n[-1] if n[-1] >= n[0] else int(str(n[0])[:len(str(n[0])) - len(str(n[-1]))] + str(n[-1]))


# ------------------------------------------------------------------ texte établi (place des lemmes)
def accolade(s, i):
    p = 0
    for j in range(i, len(s)):
        if s[j] == '{' and s[j - 1] != '\\':
            p += 1
        elif s[j] == '}' and s[j - 1] != '\\':
            p -= 1
            if p == 0:
                return s[i + 1:j], j + 1
    return s[i + 1:], len(s)


def texte_etabli():
    T, cour = OrderedDict(), None
    for f in sorted(glob.glob(RACINE + '/edition/folios/*/texte.tex'), key=lambda x: (x.split('/')[-2][1:4], x.split('/')[-2][4])):
        for l in open(f, encoding='utf8'):
            if not l.startswith('\\vers'):
                continue
            m = re.match(r'\\vers\[([^\]]*)\]', l)
            o, i, A = m[1] if m else '', m.end() if m else 5, []
            k = re.search(r'n=(\d+)', o)
            cour = int(k[1]) if k else cour
            while l[i:i + 1] == '{' and len(A) < 3:
                x, i = accolade(l, i)
                A.append(x)
            if len(A) == 3 and cour:
                T[cour] = T.get(cour, '') + lettres(re.sub(r'\\[a-z]+', '', A[2]))
    return T


def place(T, v, lemme):
    """(vers, rang dans le vers) du début du lemme"""
    a, b = premier(v), max(premier(v), dernier(v))
    tete = lettres(re.split(r'…|\(|—', lemme)[0]) or lettres(lemme)
    for n in range(a, b + 2):
        for q in (len(tete), 8, 5, 3):
            i = (T.get(n, '') + T.get(n + 1, '')[:12]).find(tete[:q]) if q <= len(tete) else -1
            if i >= 0:
                return (n, i, True)
    return (a, 99, False)


# ------------------------------------------------------------------ micro-apparat
def mots(s):
    return re.findall(r"[\w᾽⟨⟩\[\]†]+", s)


def cle(t):
    t = unicodedata.normalize('NFD', t.lower()).replace('\u0300', '\u0301').replace('ς', 'σ')
    return unicodedata.normalize('NFC', re.sub(r'[᾽⟨⟩\[\]]', '', t))


def variantes(a, b):
    """variantes de b par rapport à la citation principale a ; None si les deux textes sont trop différents"""
    A, B, out = mots(a), mots(b), []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [cle(t) for t in A], [cle(t) for t in B], autojunk=False).get_opcodes():
        x, y = ' '.join(A[i1:i2]), ' '.join(B[j1:j2])
        if op == 'equal':
            continue
        if op == 'delete':
            out.append('om. ' + (x if i2 - i1 < 5 else A[i1] + ' … ' + A[i2 - 1]))
        elif op == 'insert':
            out.append(('praem. ' if i1 == 0 else 'add. ') + y)
        elif difflib.SequenceMatcher(None, lettres(x), lettres(y)).ratio() > .6 and i2 - i1 == j2 - j1:
            out.append(y)
        else:
            out.append(y + ' pro ' + (x if i2 - i1 < 5 else A[i1] + ' … ' + A[i2 - 1]))
    s = ' ; '.join(out)
    return None if len(out) > 6 or len(s) > .8 * len(a) + 12 else s


def redondant(a, b):
    x, y = lettres(a), lettres(b)
    if min(len(x), len(y)) < 10 or max(len(x), len(y)) > 1.7 * min(len(x), len(y)):
        return False
    return x == y or difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() > .84


# ------------------------------------------------------------------ articles
def lieu(e):
    ref, cat = norm_ref(e['ref']), e['categorie']
    cit = nettoyer(e.get('citation') or '')
    cit = sans_francais(cit, ref)
    if re.match(r'Ar\. Thesm\. \d', ref) and etendue(ref) and re.search('[α-ω]', cit) and not cit.startswith('('):
        cit = aligner(*etendue(ref), cit)[0] or cit                    # la pièce se cite d'après le texte établi
    if ref.startswith('Hsch.'):
        cit = net_hsch(cit)
    return dict(ref=ref, cat=cat, cit=cit, P=int(e.get('pertinence') or 1), tri=(-int(e.get('pertinence') or 1), RANG_CAT.get(cat, 9)) + cle_tri(ref, cat), idem=[], src=e)


def article(L):
    """fond les redondances, trie, met en page ; rend (texte, nombre de lieux)"""
    # témoin principal : l'ordre des catégories et des auteurs, non la pertinence
    pris = []
    for x in sorted(L, key=lambda x: x['tri'][1:]):
        for y in pris:
            if x['cit'] and y['cit'] and x['ref'] == y['ref'] and lettres(x['cit']) in lettres(y['cit']):
                y['double'] = y.get('double', 0) + 1
                break
            if redondant(y['cit'], x['cit']):
                v = variantes(y['cit'], x['cit'])
                if v is not None:
                    y['idem'].append((x, v))
                    break
        else:
            pris.append(x)
    for y in pris:
        y['tri'] = (min([y['tri'][0]] + [x['tri'][0] for x, _ in y['idem']]),) + y['tri'][1:]
    pris.sort(key=lambda x: x['tri'])
    S, prec = [], None
    for y in pris:
        t = ('\\textit{Test.} ' if y['cat'] == 'testimonium' and prec != 'testimonium' else '') + tex_ref(y['ref']) + (' ' + echap(y['cit']) if y['cit'] else '')
        if y['idem']:
            t += ' ; \\textit{idem} ' + ', '.join(tex_ref(x['ref']) + (f' ({echap(v)})' if v else '') for x, v in y['idem'])
        S.append(t)
        prec = y['cat']
    return ' ; '.join(S), sum(1 + len(y['idem']) for y in pris), sum(y.get('double', 0) for y in pris)


def rediger(folio, T):
    d = f'{RACINE}/edition/folios/{folio}/'
    F = [f for f in sorted(glob.glob(d + 'paralleles_*.json')) if 'non_verifies' not in f]
    E = [e for f in F for e in json.load(open(f, encoding='utf8')) if not e.get('a_retirer')]
    for e in E:                                         # « lemme … (528–530) » : l'étendue passe dans le numéro
        m = re.search(r'\s*\((\d+[–-]\d+)\)\s*$', e['lemme'])
        if m:
            e['v'], e['lemme'] = m[1], e['lemme'][:m.start()]
    G = OrderedDict()
    for e in E:
        G.setdefault((premier(e['v']), lettres(e['lemme'])), []).append(e)
    # variantes d'un même lemme (« ὑπὸ λίθῳ γὰρ παντί που », « … που χρὴ ») : un seul article, sous le lemme le plus long
    for k in sorted(G, key=lambda k: len(k[1])):
        n, l = k
        debut = [lettres(w) for w in re.split(r'[\s…]+', re.split(r'…|\(', G[k][0]['lemme'])[0]) if lettres(w)]
        for k2 in sorted(G, key=lambda k: -len(k[1])):
            if k2 != k and k in G and k2[0] == n and len(debut) >= 3 and k2[1].startswith(''.join(debut)) and '(' not in G[k][0]['lemme'] + G[k2][0]['lemme'] \
                    and dernier(G[k][0]['v']) == dernier(G[k2][0]['v']):
                G[k2] += G.pop(k)
    A, absents = [], []
    for (n, _), L in G.items():
        v = max((vers(e['v']) for e in L), key=len)
        lemme = nettoyer(L[0]['lemme'])
        p = place(T, v, lemme)
        if not p[2]:
            absents.append((v, lemme))
        t, k, dd = article([lieu(e) for e in L])
        A.append(((p[0] if p[0] < 9999 else n, p[1], -(dernier(v) - premier(v)), -len(lemme)), v, lemme, t, k, dd))
    A.sort(key=lambda a: a[0])
    v0, v1 = min(premier(a[1]) for a in A), max(dernier(a[1]) for a in A)
    s = f'% paralleles.tex — {folio}, vv. {v0}–{v1} : loci paralleli. Rédigé par outils/paralleles/rediger.py\n% à partir des collectes vérifiées ({", ".join(os.path.basename(f) for f in F)}) ; règles : edition/CONVENTIONS.md § 4\n'
    s += ''.join(f'\\lp{{{v} {echap(l)}]}}{{{t}}}\n' for _, v, l, t, _, _ in A)
    return s, len(E), len(A), sum(a[4] for a in A), sum(a[5] for a in A), absents


if __name__ == '__main__':
    T = texte_etabli()
    for fo in [a for a in sys.argv[1:] if a.startswith('f')]:
        s, n, a, k, dbl, absents = rediger(fo, T)
        q = f'{RACINE}/edition/folios/{fo}/paralleles.tex' if '--ecrire' in sys.argv else f'{RACINE}/.travail/paralleles/{fo}.tex'
        os.makedirs(os.path.dirname(q), exist_ok=True)
        open(q, 'w', encoding='utf8').write(s)
        assert k + dbl == n, (fo, 'lieux perdus', n, k, dbl)
        print(f'{fo} : {n} lieux, {a} articles, {s.count("textit{idem}")} fusions, {dbl} doublons exacts ; lemmes hors du texte : {len(absents)}')
        for x in absents[:12]:
            print('   ', *x)
