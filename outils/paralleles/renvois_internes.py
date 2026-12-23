#!/usr/bin/env python3
"""Renvois internes « Ar. Thesm. n » : la citation doit être celle du texte établi dans l'édition.

    python3 outils/paralleles/renvois_internes.py            liste les écarts (tous les paralleles.tex)
    python3 outils/paralleles/renvois_internes.py --ecrire   remplace les citations qui s'en écartent

rediger.py appelle aligner() : les pages rédigées depuis les collectes sont toujours à jour."""
import difflib, glob, os, re, sys, unicodedata
RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def lettres(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^α-ω]', '', s.replace('ς', 'σ'))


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


def texte():
    """[(vers, locuteur, mots)] dans l'ordre de l'édition"""
    T, cour, qui = [], 0, ''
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
            if len(A) == 3:
                qui = A[0] or qui
                t = re.sub(r'\\[a-zA-Z]+\{?|[{}$|]', ' ', A[2])
                T.append((cour, qui, t.split()))
    return T


T = texte()
MOTS = [(w, v, q, n) for n, (v, q, L) in enumerate(T) for w in L if lettres(w)]


def aligner(v0, v1, cit):
    """la même citation dans le texte établi ; None si elle y est déjà ou si l'on ne la retrouve pas"""
    seg, neuf, change = re.split(r'(\s*…\s*)', cit), [], False
    a = next((i for i, m in enumerate(MOTS) if m[1] >= v0 - 1), 0)
    b = next((i for i, m in enumerate(MOTS) if m[1] > v1 + 2), len(MOTS))
    F = MOTS[a:b]
    K = [lettres(m[0]) for m in F]
    for s in seg:
        W = [w for w in re.split(r'[\s/]+', re.sub(r'\([^()]*\)', ' ', s)) if lettres(w)]
        if not W or not F:
            neuf.append(s)
            continue
        C = [lettres(w) for w in W]
        if ''.join(C) in ''.join(K):
            neuf.append(s)
            continue
        best = (0, 0, 0)
        for i in range(len(K)):
            for n in range(max(1, len(C) - 3), len(C) + 5):
                if i + n > len(K):
                    break
                r = difflib.SequenceMatcher(None, ''.join(C), ''.join(K[i:i + n]), autojunk=False).ratio()
                if r > best[0] + 1e-9:
                    best = (r, i, i + n)
        if best[0] < .62:
            return None, best[0]
        i, j = best[1], best[2]                             # bords : des mots qui répondent à ceux de la citation
        proche = lambda x, L: any(difflib.SequenceMatcher(None, x, y).ratio() >= .6 for y in L)
        while j - i > 1 and not proche(K[i], C[:3]):
            i += 1
        while j - i > 1 and not proche(K[j - 1], C[-3:]):
            j -= 1
        out, prec = [], None
        for w, v, q, n in F[i:j]:
            if prec is not None and q != prec[0]:            # changement d'interlocuteur
                out[-1] = out[-1].rstrip('—')
                out.append('—')
            elif prec is not None and n != prec[1]:
                out.append('/')
            out.append(w)
            prec = (q, n)
        neuf.append(' '.join(out).strip(' .,;:·—'))
        change = True
    return (''.join(neuf) if change else None), 1


def etendue(ref):
    m = re.match(r'(?:Ar\. )?Th(?:esm)?\. (\d+)\w?(?:[–-](\d+))?', ref)
    if not m:
        return None
    a, b = int(m[1]), m[2]
    b = int(b) if b else a
    return a, (b if b >= a else int(str(a)[:len(str(a)) - len(str(b))] + str(b)))


if __name__ == '__main__':
    sys.path.insert(0, os.path.join(RACINE, '.travail/audit_20261223/paralleles'))
    n = perdus = 0
    for f in sorted(glob.glob(RACINE + '/edition/folios/*/paralleles.tex')):
        s = open(f, encoding='utf8').read()

        def change(m):
            global n, perdus
            cit = m[3]
            if cit.startswith('(') or not re.search('[α-ω]', cit):
                return m[0]
            v0 = int(m[2].split('–')[0].rstrip('abcdef'))
            v1 = etendue('Thesm. ' + re.sub(r'[a-f]', '', m[2]))[1]
            x, r = aligner(v0, v1, cit)
            if x is None:
                if r < 1:
                    perdus += 1
                    print(f'?? {f.split("/")[-2]} v. {m[2]} : {cit[:90]}')
                return m[0]
            n += 1
            print(f'{f.split("/")[-2]} v. {m[2]}\n   − {cit[:150]}\n   + {x[:150]}')
            return m[1] + x
        t = '\n'.join(l if l.startswith('%') else re.sub(r'(?<!Σ )(?<!R )(?<!Σ~)(Ar\.~\\textit\{Thesm\.\}~(\d+[a-f]?(?:–\d+[a-f]?)?) )((?:[^;{}]|;(?! ))+?)(?= ; |\}|$)', change, l) for l in s.split('\n'))
        if t != s and '--ecrire' in sys.argv:
            open(f, 'w', encoding='utf8').write(t)
    print(n, 'citations à aligner ;', perdus, 'non retrouvées')
