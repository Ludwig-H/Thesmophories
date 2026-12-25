#!/usr/bin/env python3
"""Contrôle les données des trois index (edition/donnees/index_*.tsv).

    python3 outils/index/controler_index.py

Hésychius : la glose existe, le tome et la page sont ceux de l'édition, chaque morceau de l'extrait (entre « … ») est
mot pour mot dans le texte du lexique, le mot est dans le vers imprimé. Proverbes et images : le mot grec est dans le vers
imprimé, la vedette n'est pas en double, les renvois « crit. », « comm. », « app. », « par. » existent.
Le lexique décodé (.sources/corpus/hesychius/gloses.jsonl.gz) n'est pas versionné : sans lui, ces contrôles sont sautés."""
import collections, csv, glob, gzip, json, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def nu(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)).replace('ς', 'σ')
    return re.sub(r'[^α-ωa-z0-9]', '', s)


def lis(nom):
    p = f'{R}/edition/donnees/{nom}.tsv'
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf8') as f:
        return [{k: (v or '').strip() for k, v in r.items()} for r in csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE)]


def plage(v):
    out = []
    for a, b in re.findall(r'(\d+)(?:\s*[–-]\s*(\d+))?', v):
        a = int(a); b = int(b) if b else a
        if b < a:
            b = int(str(a)[:len(str(a)) - len(str(b))] + str(b))
        out += range(a, min(b, a + 60) + 1)
    return out


VERS, ART = collections.defaultdict(str), collections.defaultdict(set)
for f in sorted(glob.glob(f'{R}/edition/folios/*/texte.tex')):
    n = None
    for l in open(f, encoding='utf8'):
        m = re.match(r'\\vers(?:\[([^\]]*)\])?\{[^{}]*\}\{[^{}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}', l)
        if m:
            k = re.search(r'\bn=(\d+)', m[1] or ''); n = int(k[1]) if k else n
            VERS[n] += ' ' + re.sub(r'\\[a-zA-Z]+', '', m[2])
for f in glob.glob(f'{R}/edition/folios/*/*.tex'):
    k = {'critique': 'crit.', 'commentaire': 'comm.', 'apparat': 'app.', 'paralleles': 'par.'}.get(os.path.basename(f)[:-4])
    if k:
        for m in re.finditer(r'(?m)^\\(?:cc|comm|app|lp)\{((?:[^{}]|\{[^{}]*\})*)\}', open(f, encoding='utf8').read()):
            t = re.sub(r'\\[a-zA-Z]+|[{}]', '', m[1]); mm = re.match(r'\s*\d+[a-z]?(?:\s*[–-]+\s*\d+)?', t)
            if mm:
                ART[k] |= set(plage(mm[0].replace('--', '–')))

pb = collections.Counter()


def dire(genre, *x):
    pb[genre] += 1
    print(f'{genre} :', *x)


def mot_dans(r, mot, ou):
    t = nu(''.join(VERS[v] for v in plage(r['vers'])))
    for m in re.split(r'…|\.\.\.| / | ; ', mot):
        if nu(m) and re.search('[α-ω]', nu(m)) and nu(m) not in t:
            dire('mot absent du vers', ou, r['vers'], m.strip())


INTERNE_RX = re.compile(
    r'ARBITRAGES_OUVERTS|CONVENTIONS\.md|testimonia\.md|\.(?:md|tsv|json|xml)\b|'
    r'collecte\s+f\d|la collecte\b|dossier des parallèles|\bde 2023\b|cliché ne tranche|l[\'’]auteur\b',
    re.I,
)


def propre(r, cols, ou):
    for c in cols:
        v = r.get(c, '')
        if v and INTERNE_RX.search(v):
            dire('note interne', ou, r.get('vers', ''), f'{c}={v[:90]}')


def renvois(r, ou):
    for x in r['traite'].split('|'):
        x = x.strip(); m = re.match(r'(crit\.|comm\.|app\.|par\.)\s*(\d.*)?$', x)
        if x and not m:
            dire('renvoi illisible', ou, r['vers'], x)
        elif x:
            cible = m[2] if m[2] else r['vers']
            if cible and not (set(plage(cible)) & ART[m[1]]):
                dire('renvoi sans article', ou, r['vers'], x)


G = {}
p = f'{R}/.sources/corpus/hesychius/gloses.jsonl.gz'
if os.path.exists(p):
    for l in gzip.open(p, 'rt', encoding='utf8'):
        d = json.loads(l); G[d['ref']] = d
H = lis('index_hesychius') + [dict(r, vers='', mot='', traite='', annexe=1) for r in lis('index_hesychius_annexe')]
vu = collections.Counter()
for r in H:
    g = r['glose']; vu[(r['vers'], g)] += 1
    if G:
        d = G.get(g)
        if not d:
            dire('glose inconnue', g, r['vers']); continue
        if r.get('page') and (str(d['page']) != r['page'] or r['tome'] != d['edition'].split()[-1]):
            dire('tome ou page', g, r['tome'], r['page'], '≠', d['edition'], d['page'])
        # sans les renvois des éditeurs ni les sigles des manuscrits de Cyrille (vg3AS11Σ, gκυμ12…)
        base = re.sub(r'\S*[A-Za-z0-9]\S*|(?<!\S)Σ(?=[.,;·\s]|$)', '', re.sub(r'\([^()]*\)', '', d['texte']))
        t = nu(base); t2 = nu(d['texte']); t3 = nu(re.sub(r'\[[^\]]*\]', '', base))
        for m in re.split('…', re.sub(r'\([^()]*\)|\[[^\]]*\]', '', r['extrait'])):
            if nu(m) and nu(m) not in t and nu(m) not in t2 and nu(m) not in t3:
                dire('extrait non conforme', g, m.strip(), '| lexique :', d['texte'][:160])
    if r['vers']:
        mot_dans(r, r['mot'], g); renvois(r, g)
    propre(r, ('lemme', 'extrait', 'apport', 'reserve'), g)
for k, n in vu.items():
    if n > 1: dire('doublon', *k)
P, I = lis('index_proverbes'), lis('index_images')
for r in P:
    mot_dans(r, r['texte'], r['vedette'][:30]); renvois(r, r['vedette'][:30]); propre(r, ('vedette', 'sens', 'reserve'), r['vedette'][:30])
for r in I:
    mot_dans(r, r['grec'], r['image'][:30]); renvois(r, r['image'][:30]); propre(r, ('image', 'reserve'), r['image'][:30])
ved = collections.defaultdict(set)
for r in P: ved[nu(r['vedette'])].add(r['vedette'])
for k, s in ved.items():
    if len(s) > 1: dire('vedettes voisines', *s)
print(f'{len(H)} gloses, {len(P)} proverbes, {len(I)} images ;', dict(pb) or 'rien à signaler')
sys.exit(1 if pb else 0)
