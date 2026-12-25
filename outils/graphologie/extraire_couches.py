#!/usr/bin/env python3
"""Extrait les interventions balisées des 30 folios DiploXML vers ravennas/graphologie/couches_30folios.tsv.

    python3 outils/graphologie/extraire_couches.py            # régénère couches_30folios.tsv et affiche les bilans
    python3 outils/graphologie/extraire_couches.py --verifier # vérifie que couches_30folios.tsv est synchronisé (code 1 sinon)
"""
import collections, csv, glob, os, sys, unicodedata
import xml.etree.ElementTree as ET

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CIBLE = os.path.join(RACINE, 'ravennas', 'graphologie', 'couches_30folios.tsv')
COLS = ['folio', 'ligne', 'vers', 'element', 'categorie', 'main', 'repasse', 'instrument', 'detail', 'contexte']

CAHIER21 = {'f162v', 'f163r', 'f163v', 'f164r', 'f164v', 'f165r', 'f165v', 'f166r', 'f166v'}
CAHIER22 = {'f167r', 'f167v', 'f168r', 'f168v', 'f169r', 'f169v', 'f170r', 'f170v',
            'f171r', 'f171v', 'f172r', 'f172v', 'f173r', 'f173v', 'f174r', 'f174v'}
CAHIER23 = {'f175r', 'f175v', 'f176r', 'f176v', 'f177r'}


def strip_acc(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))


def classify_subst(old, new):
    bo, bn = strip_acc(old), strip_acc(new)
    if bo != bn or len(bo) != 1 or len(bn) != 1:
        return 'lettre_ou_mot'
    d_old = ''.join(c for c in unicodedata.normalize('NFD', old) if unicodedata.combining(c))
    d_new = ''.join(c for c in unicodedata.normalize('NFD', new) if unicodedata.combining(c))
    if '\u0300' in d_old and '\u0301' in d_new and '\u0342' not in d_old and '\u0342' not in d_new:
        return 'accent_grave_vers_aigu'
    if '\u0301' in d_old and '\u0300' in d_new and '\u0342' not in d_old and '\u0342' not in d_new:
        return 'accent_aigu_vers_grave'
    if any(x in d_old for x in ('\u0300', '\u0301', '\u0342')) and not any(x in d_new for x in ('\u0300', '\u0301', '\u0342')):
        return 'accent_suppression'
    if '\u0342' in d_old or '\u0342' in d_new:
        return 'accent_circonflexe'
    return 'diacritique_autre'


def text_of(el):
    return ''.join(el.itertext())


def clean_ctx(node):
    parts = []
    if node.text:
        parts.append(node.text)
    for ch in node:
        if ch.tag in ('nota', 'del', 'signe', 'parag'):
            pass
        elif ch.tag == 'subst':
            add = ch.find('add')
            if add is not None:
                parts.append(clean_ctx(add))
        elif ch.tag == 'abbr':
            parts.append(text_of(ch) + ch.attrib.get('dev', ''))
        else:
            parts.append(clean_ctx(ch))
        if ch.tail:
            parts.append(ch.tail)
    return ''.join(parts)


def extraire():
    rows = []
    sch_par_main = collections.Counter()
    nb_lignes = 0
    for p in sorted(glob.glob(os.path.join(RACINE, 'ravennas', 'transcription', 'f*.xml'))):
        f = os.path.basename(p)[:-4]
        root = ET.parse(p).getroot()
        for sch in root.findall('./scholies/sch'):
            sch_par_main[sch.attrib.get('main', '') or 'R?'] += 1
        for l in root.findall('./lignes/l'):
            nb_lignes += 1
            ln = l.attrib.get('n', '')
            v = l.attrib.get('v', '')
            ctx = clean_ctx(l).strip()

            def walk(node, in_subst=False, in_del=False):
                for ch in node:
                    tag = ch.tag
                    if tag == 'nota':
                        rows.append((f, ln, v, 'nota', 'nota', ch.attrib.get('main', '') or 'R?',
                                     ch.attrib.get('repasse', ''), ch.attrib.get('instrument', ''), text_of(ch), ctx))
                        walk(ch, in_subst=in_subst, in_del=in_del)
                    elif tag == 'subst':
                        d, a = ch.find('del'), ch.find('add')
                        dt = text_of(d) if d is not None else ''
                        at = text_of(a) if a is not None else ''
                        cat = classify_subst(dt, at)
                        det = f"{dt}→{at} ({d.attrib.get('type', '') if d is not None else ''}/{a.attrib.get('place', '') if a is not None else ''})"
                        rows.append((f, ln, v, 'subst', cat, ch.attrib.get('main', '') or 'R?',
                                     ch.attrib.get('repasse', ''), ch.attrib.get('instrument', ''), det, ctx))
                        walk(ch, in_subst=True, in_del=in_del)
                    elif tag == 'del' and not in_subst:
                        dtype = ch.attrib.get('type', '')
                        rows.append((f, ln, v, 'del', f'del_{dtype}', ch.attrib.get('main', '') or 'R?',
                                     ch.attrib.get('repasse', ''), ch.attrib.get('instrument', ''), text_of(ch) or dtype, ctx))
                        walk(ch, in_subst=in_subst, in_del=True)
                    elif tag == 'add' and not in_subst:
                        aplace = ch.attrib.get('place', '')
                        rows.append((f, ln, v, 'add', f'add_{aplace}', ch.attrib.get('main', '') or 'R?',
                                     ch.attrib.get('repasse', ''), ch.attrib.get('instrument', ''), text_of(ch) or aplace, ctx))
                        walk(ch, in_subst=in_subst, in_del=in_del)
                    elif tag == 'ras':
                        rows.append((f, ln, v, 'ras', 'ras', ch.attrib.get('main', '') or 'R?',
                                     ch.attrib.get('repasse', ''), ch.attrib.get('instrument', ''), text_of(ch), ctx))
                        walk(ch, in_subst=in_subst, in_del=in_del)
                    elif tag == 'signe':
                        stype = ch.attrib.get('type', '')
                        rows.append((f, ln, v, 'signe', f'signe_{stype}', ch.attrib.get('main', '') or 'R1',
                                     ch.attrib.get('repasse', ''), ch.attrib.get('instrument', ''), text_of(ch), ctx))
                    elif tag == 'parag' and not in_del:
                        m, rep = ch.attrib.get('main', ''), ch.attrib.get('repasse', '')
                        if (m and m != 'R1') or rep:
                            rows.append((f, ln, v, 'parag', 'parag', m or 'R1', rep, ch.attrib.get('instrument', ''), '', ctx))
                    else:
                        walk(ch, in_subst=in_subst, in_del=in_del)
            walk(l)
    return rows, sch_par_main, nb_lignes


def main():
    rows, sch, nb_lignes = extraire()
    buf = ['\t'.join(COLS)] + ['\t'.join(r) for r in rows]
    texte = '\n'.join(buf) + '\n'
    if '--verifier' in sys.argv:
        cur = open(CIBLE, encoding='utf8').read().replace('\r\n', '\n') if os.path.exists(CIBLE) else ''
        if cur == texte:
            print(f'OK : {len(rows)} interventions, {nb_lignes} lignes, {sum(sch.values())} scholies')
            return
        print(f'ÉCART : couches_30folios.tsv diffère des 30 XML ({len(rows)} interventions attendues)')
        sys.exit(1)
    open(CIBLE, 'w', encoding='utf8', newline='\n').write(texte)
    print(f'Écrit {CIBLE} : {len(rows)} interventions, {nb_lignes} lignes, {sum(sch.values())} scholies')
    print('Scholies par main :', dict(sch))
    mains = ['R1', 'R1c', 'R2', 'Rsch', 'R3', 'Rrec', 'Rmod', 'R?']
    elems = ['nota', 'subst', 'signe', 'del', 'add', 'ras', 'parag']
    print('\n=== Tableau 1.1 ===')
    for m in mains:
        sub = [r for r in rows if r[5] == m]
        cnt = collections.Counter(r[3] for r in sub)
        rep = collections.Counter(r[3] for r in sub if r[6])
        print(f'{m:5s}: ' + ' '.join(f'{e}={cnt[e]}' for e in elems) + f' | total={len(sub)} | sch={sch[m]} | rep={dict(rep)}')
    cnt_tot = collections.Counter(r[3] for r in rows)
    print('TOTAL: ' + ' '.join(f'{e}={cnt_tot[e]}' for e in elems) + f' | total={len(rows)} | sch={sum(sch.values())} | rep={sum(1 for r in rows if r[6])}')
    print('\n=== Tableau 1.2 (par cahier) ===')
    for nom, fs in [('Cahier 21', CAHIER21), ('Cahier 22', CAHIER22), ('Cahier 23', CAHIER23)]:
        sub = [r for r in rows if r[0] in fs]
        r1 = sum(1 for r in sub if r[5] in ('R1', 'R1c'))
        r2 = sum(1 for r in sub if r[5] == 'R2')
        r3 = sum(1 for r in sub if r[5] == 'R3')
        rrec = sum(1 for r in sub if r[5] == 'Rrec')
        rep = sum(1 for r in sub if r[6] == 'Rrec')
        mine = sum(1 for r in sub if r[7] == 'mine')
        ga = sum(1 for r in sub if r[4] == 'accent_grave_vers_aigu')
        sup = sum(1 for r in sub if r[4] == 'accent_suppression')
        print(f'{nom} ({len(fs)}p): R1+R1c={r1} R2={r2} R3={r3} Rrec={rrec} ({rrec/len(fs):.1f}/p) rep={rep} mine={mine} g->a={ga} ({ga/len(fs):.2f}/p) sup={sup}')
    print('\n=== Substitutions par categorie ===')
    print(collections.Counter(r[4] for r in rows if r[3] == 'subst'))
    print('=== Rrec signes/del ===')
    print('signe Rrec:', collections.Counter((r[4], r[7]) for r in rows if r[5] == 'Rrec' and r[3] == 'signe'))
    print('del Rrec:', collections.Counter((r[4], r[7]) for r in rows if r[5] == 'Rrec' and r[3] == 'del'))
    print('reperes total:', sum(1 for r in rows if r[4] == 'signe_repere'), 'mine:', sum(1 for r in rows if r[4] == 'signe_repere' and r[7] == 'mine'))


if __name__ == '__main__':
    main()
