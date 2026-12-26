#!/usr/bin/env python3
"""Références des loci paralleli : abréviations (LSJ, Kassel–Austin, Radt, Kannicht), titres en italique, ordre des auteurs.

Règles réunies des générateurs écrits page par page en novembre 2026 ; voir edition/CONVENTIONS.md § 4."""
import re
import sys

# ------------------------------------------------------------------ catégories (CONVENTIONS § 4)
RANG_CAT = {'testimonium': 0, 'aristophane': 1, 'comiques': 2, 'tragiques': 3, 'poetes': 4, 'prose': 5,
            'scholies': 6, 'lexicographes': 7, 'proverbes': 8}

ORDRE_PIECES = ['Ach.', 'Eq.', 'Nub.', 'Vesp.', 'Pax', 'Av.', 'Lys.', 'Thesm.', 'Ran.', 'Eccl.', 'Plut.', 'fr.']
ORDRE_AUTEURS = {
    'testimonium': ['Satyr.', 'Π', 'Σ', 'Poll.', 'Phryn.', 'Moer.', 'Hsch.', 'Synag.', 'Phot.', 'Suid.', 'EM', 'Zonar.', 'Apostol.', 'Eust.', 'Lex. Vind.'],
    'comiques': ['Epich.', 'Magnes', 'Chionid.', 'Cratin.', 'Cratin. Iun.', 'Crates', 'Pherecr.', 'Hermipp.', 'Eup.', 'Telecl.', 'Pl. Com.',
                 'Stratt.', 'Theopomp. Com.', 'Arar.', 'Anaxandr.', 'Anaxil.', 'Antiph.', 'Eub.', 'Ephipp.', 'Alex.', 'Timocl.', 'Men.', 'Diph.',
                 'Philem.', 'Hegesipp.', 'Strato', 'Sotad.', 'Macho', 'Mnesim.', 'Epicr.', 'Nicom.', 'Cephisod.', 'Apollod. Com.', 'Castorion',
                 'Com. adesp.', 'Philetaer.', 'Theophil.', 'Sosicr.', 'Sophr.', 'Polyzel.', 'Philyll.', 'Philonid.', 'Philippid.', 'Nicostr. Com.',
                 'Metag.', 'Xenarch.', 'Epinic.', 'Macho', 'Damox.', 'Aristopho', 'Callias Com.', 'Lync.', 'Plaut.', 'Ter.'],
    'tragiques': ['Eur.', '[Eur.]', 'Aesch.', '[Aesch.]', 'Soph.', 'Phryn. Trag.', 'Agatho', 'Agathon', 'Critias', 'Carcin.', 'Diogenes', 'Diog. Ath.',
                  'Trag. adesp.'],
    'poetes': ['Il.', 'Od.', 'h.', 'Batr.', 'Hes.', 'Archil.', 'Semon.', 'Hippon.', 'Tyrt.', 'Alcm.', 'Terp.', 'Sapph.', 'Alc.', 'Asius', 'Thgn.', 'Ibyc.',
               'Anacr.', 'Lasus', 'Parm.', 'Emp.', 'Simon.', 'Pratin.', 'Pi.', 'B.', 'Timoth.', 'Scol.', 'Carm.', 'Call.', 'Theoc.', 'Mosch.',
               'Leon.', 'Alc. Mess.', 'Diocl.', 'A.R.', 'Herod.', 'Nic.', 'Epigr.', 'Orac.', 'Limen.', 'AP', 'Babr.', 'Mesomed.', 'Q.S.', 'Synes.',
               'Nonn.', 'Xenoph.', 'Thal.', 'Sol.', 'Lyc.', 'Damocr.', '[Bion]', 'Bion', 'Manetho', 'Q.S.', 'Catull.', 'Verg.', 'Hor.', 'Prop.', 'Ov.',
               'Pers.', 'Mart.', 'Juv.', 'Tib.', 'Cleanth.'],
    'prose': ['Heraclit.', 'Emp.', 'Hdt.', 'Hp.', '[Hp.]', 'Gorg.', 'Antipho', 'Th.', 'And.', 'Andoc.', 'Pl.', '[Pl.]', 'X.', 'Is.', 'Isoc.',
              'Aeschin.', 'D.', 'Arist.', '[Arist.]', 'Thphr.', 'Heraclid.', 'Clearch.', 'Callias', 'Timae.', 'Diog. Bab.', 'D.S.', 'D.H.', 'Str.',
              'Ph.', 'Plu.', '[Plu.]', 'D.Chr.', 'Epict.', 'Arr.', 'Luc.', '[Luc.]', 'Aristid.', 'Max.Tyr.', 'M.Ant.', 'Apollod.', 'Paus.', 'Ael.',
              'Philostr.', 'Alciphr.', 'Ath.', 'D.C.', 'D.L.', 'S.E.', 'Tatian.', 'Clem.Al.', 'Porph.', 'Basil.', 'Julian.', 'Lib.', 'Eunap.',
              'Orib.', 'Agath. Hist.', 'Demetr.', '[Longin.]', 'Vit. Hom.', 'Vit. Eur.', 'Diog.', 'Stob.', 'Democr.', 'Hippod.', '[X.]', 'Lys.', 'Din.',
              'Lycurg.', 'Plb.', 'Palaeph.', 'Hermog.', 'Tryph.', 'Ach. Tat.', 'Hld.', 'Euseb.', 'Jul.', 'Procop.', 'Cic.', 'Sen.', 'Quint.',
              'Tac.', 'Gell.', 'Theopomp. Hist.', 'Dialex.', 'Antipho Soph.', 'Thphr.', 'Ar.Byz.', 'Ar. Byz.', 'Gal.', 'Ptol.', 'Vett. Val.', 'S.E.',
              'Orig.', 'Thdt.', 'Longus', 'Longin.', 'LXX', 'Ev.Luc.', 'Ep.Gal.', 'Ph.', 'Sall.', 'Vit. Eur.', 'P.-L. Courier', 'Rabelais', 'Hyp.', '[D.]', 'Alcid.', 'SIG³', 'IG', 'Liv.', 'Ev.Matt.'],
    'scholies': ['Σ Ar.', 'Σ Thesm.', 'Σ', 'Σ Il.', 'Σ Od.', 'Σ Pi.', 'Σ Aesch.', 'Σ Soph.', 'Σ Eur.', 'Σ Luc.', 'Arg.', 'Hyp.', 'Vita Eur.', 'Eust.'],
    # Hésychius en tête (CONVENTIONS § 4), puis ordre chronologique
    'lexicographes': ['Hsch.', 'Ael.Dion.', 'Paus.Gr.', 'Poll.', 'Harp.', 'Moer.', 'Phryn.', 'Antiatt.', 'Ammon.', 'Hdn.', 'Ap.Dysc.', '[Did.]',
                      'Ioann. Alex.', 'Suet.', 'Lex. Rhet.', 'Synag.', 'Phot.', 'Suid.', 'EM', 'Zonar.', 'Eust.'],
    'proverbes': ['Thal.', 'Chilon', 'Pythag.', 'LXX', 'Ph.', 'Zen.', 'Diogenian.', 'Plu.', 'Prov. Aesop.', 'Greg. Cypr.', 'Macar.', 'Apostol.', 'App. Prov.', 'Mant. Prov.', 'Prov. Bodl.',
                  'Prov. Coisl.', 'Arsen.', 'Men. Sent.', 'Men. Mon.', 'Publil. Syr.', 'Hsch.', 'Suid.', 'Σ Ar.', 'Eust.', 'Tosi', 'Erasm.'],
}

# auteurs rencontrés dans les pages suivantes (f167r–f177r)
ORDRE_AUTEURS['comiques'] += ['Susar.', '[Epich.]', 'Henioch.', 'Nicopho', 'Amphis', 'Euphro', 'Apollophan.', 'Archipp.', 'Lysipp.', 'Aristomen.', 'Ephipp.', 'Phoenicid.', 'Posidipp.', 'Bato', 'Diox.', 'Dionys. Com.', 'Crobyl.', 'Demetr. Com.', 'Axionic.', 'Heraclid. Com.', 'Nausicr.', 'Timocl. Com.', 'Alc. Com.']
ORDRE_AUTEURS['tragiques'] += ['Achae.', 'Dicaeog.', 'Ion Trag.', 'Chaerem.', 'Theodect.', 'Moschio', 'Sosith.', 'Lycophr. Trag.', 'Neophr.', 'Aristarch. Trag.', 'Astyd.']
ORDRE_AUTEURS['poetes'] += ['Demod.', 'Praxill.', 'Corinn.', '[Opp.]', 'Opp.', 'Arat.', 'D.P.', 'Man.', 'Musae.', 'Coluth.', 'Tryph.', 'Lucr.', 'Phaedr.', 'Stat.', 'Sil.', 'V.Fl.', 'Auson.', 'Claud.', 'Phocyl.', '[Phoc.]', 'Mimn.', 'Callin.', 'Stesich.', 'Telest.', 'Melanipp.', 'Orph.', 'Emp.']
ORDRE_AUTEURS['prose'] += ['Alcim.', 'Satyr.', 'App.', 'Plin.', 'Val. Max.', 'Numen.', 'Iamb.', 'Plot.', 'Petron.', 'Vit.', 'Acta Thom.', 'Athenag.', 'Act.Ap.', 'Ep.Philem.', 'Aen. Tact.', 'Aen.Tact.', 'Hermipp. Hist.', 'Varro', 'Colum.', 'Apul.', 'Macr.', 'Serv.', 'Suet.', 'Vitr.', 'Diocl.', 'Dsc.', 'Aret.', 'Sor.', 'Ruf.', 'Aët.', 'Paul.Aeg.', 'Polyaen.', 'Onos.', 'Just. Epit.', 'Nep.', 'Curt.', 'Hyg.', 'Ant. Lib.', 'Conon', 'Parth.', 'Charito', 'X.Eph.', 'P.Oxy.', 'P.Cair.', 'Phld.', 'Demetr. Eloc.', 'Them.', 'Him.', 'Chor.', 'Aen.Gaz.', 'Procl.', 'Hierocl.', 'Simp.', 'Olymp.', 'Hecat.', 'Hellanic.', 'Pherecyd.', 'Philoch.', 'Ctes.', 'Critias']
ORDRE_AUTEURS['comiques'] += ['Dioxipp.', 'Canthar.', 'Epig.', '[Alex.]', '[Philem.]', '[Diph.]', 'Pompon.', 'Autocr.']
ORDRE_AUTEURS['poetes'] += ['Timocr.', 'Aristeas,', 'Aristeas', 'Bacchyl.', 'PMG', 'Lycophronid.', '[Theoc.]', '[Mosch.]', 'Antip. Thess.', 'Marc. Arg.', 'Anth. Pl.', 'Paul. Sil.', '[Men.]', 'Pamphil. Sic.', '[Pythag.]', 'Priap.', 'Hedyl.']
ORDRE_AUTEURS['tragiques'] += ['Agathon,', 'Agathon', '[Greg. Naz.]', 'Aristarch. Teg.']
ORDRE_AUTEURS['prose'] += ['[Andoc.]', '[Xen.]', '[Aeschin.]', 'Demad.', '[Sosiad.]', 'Aesop.', 'Teles', 'Chrysipp.', 'Philo,', 'J.', 'NT', 'Muson.', 'Theon Sm.', '[Alex.Aphr.]', '[Aristid.]', 'Callistr.', 'Plotin.', 'Firm. Mat.', 'Phanodem.', 'Theodor. Hieropol.', 'Tiberius,', 'Tiberius']
ORDRE_AUTEURS['lexicographes'] += ['Anecd. Bekk.', 'An.Par.']
ORDRE_AUTEURS['testimonium'] += ['Epim. Hom.', 'Hdn.', 'St.Byz.', 'Harp.', 'Ath.', 'Stob.', 'Plu.', 'Clem.Al.', 'Et. Gen.', 'Et. Gud.', 'Antiatt.', 'Ammon.', 'Priscian.', 'Laur.', 'Com. adesp.']
ORDRE_AUTEURS['lexicographes'] += ['St.Byz.', 'Et. Gen.', 'Et. Gud.', 'Et. Sym.', 'Tim.', 'Ptol. Ascal.', 'Greg. Cor.', 'Thom. Mag.', 'Philem. Lex.', 'Apollon. Lex.', 'Erot.', 'Gal. Lex.', 'Choerob.', 'Theognost.', 'Jo.Alex.', 'Lex. Vind.', 'Lex. Patm.', 'Lex. Cantabr.', 'AB', 'Festus', 'Isid.', 'Gloss.']
ORDRE_AUTEURS['testimonium'] += ['Et. Sym.']
ORDRE_AUTEURS['prose'] += ['Metrol.']
ORDRE_AUTEURS['proverbes'] += ['Ar.', 'Prov. Vat.', 'Prov. Ath.', 'Zen. Ath.', 'Otto', 'Greg. Cypr. M.', 'Greg. Cypr. L.', 'Rupprecht']

ORDRE_GLOBAL = (ORDRE_AUTEURS['poetes'] + ORDRE_AUTEURS['comiques'] + ORDRE_AUTEURS['tragiques'] + ORDRE_AUTEURS['prose']
                + ORDRE_AUTEURS['lexicographes'] + ['Artem.', 'Zonar.', 'Crates', '2 Ep.', 'Call.', 'Critias', 'Sophron'])

# ------------------------------------------------------------------ références
def ROMAIN(r):
    v = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100}
    r = r.lower(); t = 0
    for k, c in enumerate(r):
        t += -v[c] if k + 1 < len(r) and v[r[k + 1]] > v[c] else v[c]
    return t


# abréviations du LSJ ; Kassel–Austin pour Aristophane et les comiques, TrGF pour les tragiques (§ 4)
REMPL = [
    (r'^Sud\.', 'Suid.'), (r'(?<=[ (])Sud\. ', 'Suid. '), (r'^Hom\. Il\.', 'Il.'), (r'^Hom\. Od\.', 'Od.'),
    (r'(?<=[ (])Hom\. Il\.', 'Il.'), (r'(?<=[ (])Hom\. Od\.', 'Od.'), (r'^\[Hom\.\] Batr\.', 'Batr.'),
    (r'^h\.Hom\. Ap\.', 'h.Ap.'), (r'^h\.Hom\. Cer\.', 'h.Cer.'), (r'^h\.Hom\. Merc\.', 'h.Merc.'), (r'^h\.Hom\. Ven\.', 'h.Ven.'),
    (r'^Pind\. Pyth\.', 'Pi. P.'), (r'^Pind\. Ol\.', 'Pi. O.'), (r'^Pind\. Nem\.', 'Pi. N.'), (r'^Pind\. Isthm\.', 'Pi. I.'),
    (r'^Pind\. ', 'Pi. '), (r'^Σ Pind\. Pyth\.', 'Σ Pi. P.'), (r'^Σ Pind\. Ol\.', 'Σ Pi. O.'), (r'^Σ Pind\. Nem\.', 'Σ Pi. N.'),
    (r'^Σ Pind\. Isthm\.', 'Σ Pi. I.'), (r'\(Pind\.\)', '(Pi.)'),
    (r'^Σ Hom\. Il\.', 'Σ Il.'), (r'^Σ Hom\. Od\.', 'Σ Od.'),
    (r'^Plut\. ', 'Plu. '), (r'^\[Plut\.\]', '[Plu.]'), (r'ap\. Plut\. ', 'ap. Plu. '),
    (r'^Hippoc\.', 'Hp.'), (r'^Xen\.', 'X.'), (r'^Thuc\.', 'Th.'), (r'^Dem\.', 'D.'), (r'^Apost\. ', 'Apostol. '),
    (r'^Clem\. Al\.', 'Clem.Al.'), (r'Diog\. Laert\.', 'D.L.'), (r'^Dion\. Hal\. Ant\. Rom\.', 'D.H.'), (r'^Diod\. Sic\.', 'D.S.'),
    (r'^Dio Chrys\. Or\.', 'D.Chr.'), (r'^Cass\. Dio', 'D.C.'), (r'^Sext\. Emp\. Math\.', 'S.E. M.'), (r'^M\. Ant\.', 'M.Ant.'),
    (r'^Max\. Tyr\.', 'Max.Tyr.'), (r'^Ap\. Dysc\.', 'Ap.Dysc.'), (r'^Emped\. B', 'Emp. B'),
    (r'^Arist\. Poet\.', 'Arist. Po.'), (r'^Pl\. Resp\.', 'Pl. R.'), (r'^Pl\. Leg\.', 'Pl. Lg.'), (r'^Pl\. Symp\.', 'Pl. Smp.'),
    (r'^Pl\. Hp\. [Mm]i\.', 'Pl. Hp.Mi.'), (r'^Pl\. Soph\.', 'Pl. Sph.'),
    (r'^Luc\. D Deor\.', 'Luc. DDeor.'), (r'^Luc\. Merc\. [Cc]ond\.', 'Luc. Merc.Cond.'), (r'^Luc\. Hist\. conscr\.', 'Luc. Hist.Conscr.'),
    (r'^Luc\. Rh\. Pr\.', 'Luc. Rh.Pr.'), (r'^Eur\. Rhes\.', '[Eur.] Rhes.'), (r'^Theoc\. Id\.', 'Theoc.'),
    (r'^Tosi, Dictionnaire n°', 'Tosi n°'), (r'^Tosi (?:n° )?(?=\d)', 'Tosi n° '),
    (r'^Eust\. Il\. ', 'Eust. '), (r'^Eust\. (\d+), (\d+)', r'Eust. \1.\2'),
    (r'N²\.', 'N.²'), (r'\bN²', 'N.²'), (r' K\.(?=$|[ ,;)])', ' Kock'),
    (r'^Σ Thesm\.', 'Σ Ar. Thesm.'), (r'^Σ (Ach|Eq|Nub|Vesp|Pax|Av|Lys|Ran|Eccl|Plut)\.', r'Σ Ar. \1.'),
    (r'^Callim\. Hymn\. 2\.', 'Call. Ap. '), (r'^Callim\. ', 'Call. '), (r'^Crit\. fr\.', 'Critias fr.'),
    (r'^Plu\. Prov\. Alex\.', 'Plu. Prov.Alex.'), (r'(?<=ap\. )\[Plut\.\]', '[Plu.]'), (r'(?<=ap\. )Plut\. ', 'Plu. '),
    (r' Nauck(?= \()', ' N.²'),
    # f163r
    (r'^Ar\. Pax\. ', 'Ar. Pax '), (r'^Σ R Ar\. ', 'Σ Ar. '), (r'^Tosi n\. ', 'Tosi n° '), (r'^Ap\. Rh(?:od)?\. ', 'A.R. '),
    (r'^Andoc\. ', 'And. '), (r'^Isae\. ', 'Is. '), (r'^Polyb\. ', 'Plb. '), (r'^Heliod\. ', 'Hld. '), (r'^Diogen\. ', 'Diogenian. '),
    (r'^\[Eur\.\] Rhes\.', '[Eur.] Rh.'), (r'^\[Xen\.\] Ath\. Pol\.', '[X.] Ath.'), (r'^Arist\. Ath\. Pol\.', 'Arist. Ath.'),
    (r'^Dion\. Hal\. ', 'D.H. '), (r'(?<=ap\. )Dion\. Hal\. ', 'D.H. '), (r'^Ter\. Andr\. ', 'Ter. An. '), (r'^Anth\. Pal\. ', 'AP '),
    (r'^Eust\. Od\. ', 'Eust. '), (r'^Eust\. (\d+), (\d+)', r'Eust. \1.\2'), (r'^EM (\d+), (\d+)', r'EM \1.\2'),
    (r'^Ael\. Dion\. ', 'Ael.Dion. '), (r'^Paus\.Gr\. ', 'Paus.Gr. '), (r'^Agatho fr\. ap\. ', 'Agatho ap. '),
    (r'^Erasm\. Adag\. ([IV]+)\.([ivx]+)\.(\d+)', lambda m: 'Erasm. Adag. %d.%d.%s' % (ROMAIN(m.group(1)), ROMAIN(m.group(2)), m.group(3))),
    (r'^Jul\. Or\.', 'Jul. Or.'), (r'^Mesomed\. Hymn\. Sol\.', 'Mesomed. Hymn.Sol.'), (r'^Synes\. Hymn\.', 'Synes. Hymn.'),
    # f164v
    (r'^Lycoph\. Alex\.', 'Lyc.'), (r'^Q\. Smyrn\.', 'Q.S.'), (r'^Sext\. Emp\. M\.', 'S.E. M.'), (r'^Theophr\. Char\.', 'Thphr. Char.'),
    (r'^Philo Mos\.', 'Ph. Mos.'), (r'^Orig\. C\. Cels\.', 'Orig. Cels.'), (r'^NT Luke ', 'Ev.Luc. '), (r'^Ep\. Gal\. ', 'Ep.Gal. '),
    (r'^LXX Gen\. ', 'LXX Ge. '), (r'^LXX Sir\. ', 'LXX Si. '), (r'^\[Arist\.\] Physiogn\.', '[Arist.] Phgn.'),
    (r'^Luc\. D\. Mar\.', 'Luc. DMar.'), (r'^Luc\. D\. Meretr\.', 'Luc. DMeretr.'), (r'^Luc\. D\. Mort\.', 'Luc. DMort.'),
    (r'^Plu\. Cons\. ad Apoll\.', 'Plu. Cons.Apoll.'), (r'^Plu\. Cons\. Apoll\.', 'Plu. Cons.Apoll.'),
    (r'(?<=[(; ])(?<!Ar\. )Plut\. ', 'Plu. '), (r'^Asclep\. AP (\S+)', r'AP \1 (Asclep.)'), (r'^Mel\. AP (\S+)', r'AP \1 (Mel.)'),
    (r'^Strato AP (\S+)', r'AP \1 (Strato)'), (r'^Theoc\. Epigr\. ', 'Theoc. Ep. '), (r'^Machon ', 'Macho '),
    # f166v
    (r'^Xen\. Symp\.', 'X. Smp.'), (r'^X\. Symp\.', 'X. Smp.'),
    (r'^Theophr\. CP', 'Thphr. CP'), (r'^\[Dem\.\] ', '[D.] '), (r'^Ev\. Matt\. ', 'Ev.Matt. '), (r'^Lycurg\. Leoc\. ', 'Lycurg. '),
    (r'^Dem\. Ep\. ', 'D. Ep. '), (r'^Callim\. Hymn\. 5\.', 'Call. Lav.Pall. '), (r'^Callim\. Epigr\. ', 'Call. Epigr. '),
    (r'^Luc\. Jupp\. Trag\.', 'Luc. JTr.'), (r'^Luc\. Deor\. conc\.', 'Luc. Deor.Conc.'), (r'^Dio Chrys\. Or\.', 'D.Chr.'),
    (r'^Diog\. Laert\.', 'D.L.'), (r'^Hippoc\. Int\.', 'Hp. Int.'), (r'^Pind\. Ol\.', 'Pi. O.'), (r'^Pind\. Pyth\.', 'Pi. P.'),
]
# (voir plus bas) auteurs (après normalisation) : la suite, jusqu'au premier nombre, est le titre (en italique), sauf mots réservés

# règles relevées dans les autres pages (f162v–f166r) et dans les collectes f167r–f177r
REMPL = [
    (r'ϲ', 'σ'), (r'(?<![\w.])Athen\. ', 'Ath. '), (r'^(Σ )?A\. fr\. ', r'\1Aesch. fr. '), (r'^(Σ )?S\. fr\. ', r'\1Soph. fr. '), (r'^Tosi, n° ?', 'Tosi n° '), (r'^Plin\. Nat\. ', 'Plin. HN '), (r'^Catul\. ', 'Catull. '),
    (r'^Iambl\. ', 'Iamb. '), (r'^NT Ep\. Philem\. ', 'Ep.Philem. '), (r'^NT Matt\. ', 'Ev.Matt. '), (r'^(?:NT )?Act\. Ap\. ', 'Act.Ap. '), (r'^Epin\. fr\.', 'Epinic. fr.'), (r'^Nossis AP (\S+)', r'AP \1 (Nossis)'),
    (r'Ϲ', 'Σ'), (r'^Érasme, Adag\. ', 'Erasm. Adag. '), (r'^Erasm\. Adag\. \d+ \((\d+\.\d+\.\d+)\)', r'Erasm. Adag. \1'),
    (r'^Σ R (Ach|Eq|Nub|Vesp|Pax|Av|Lys|Thesm|Ran|Eccl|Plut)\b\.?', r'Σ Ar. \1.'), (r'^Σ Pax\b\.?', 'Σ Ar. Pax'),
    (r'^(Σ )?Ar\. Ra\. ', r'\1Ar. Ran. '), (r'^(Σ )?Ar\. Th\. ', r'\1Ar. Thesm. '), (r'^(Σ )?Ar\. V\. ', r'\1Ar. Vesp. '), (r'^(Σ )?Ar\. Pl\. ', r'\1Ar. Plut. '),
    (r'^(Σ )?Ar\. Nu\. ', r'\1Ar. Nub. '), (r'^(Σ )?Ar\. Ec\. ', r'\1Ar. Eccl. '), (r'^(Σ )?Ar\. Plu\. ', r'\1Ar. Plut. '), (r'^(Σ )?Ar\. Pax\. ', r'\1Ar. Pax '),
    (r'^(Σ )?E\. ', r'\1Eur. '), (r'^(Σ )?A\. (?=[A-Z])', r'\1Aesch. '), (r'^(Σ )?S\. (?=[A-Z])', r'\1Soph. '), (r'(?<=[(; ])E\. (?=fr\.|[A-Z])', 'Eur. '),
    (r'^Aesch\. (?:Ch|Choe)\. ', 'Aesch. Cho. '), (r'^Aesch\. Eu\. ', 'Aesch. Eum. '), (r'^Aesch\. Pe\. ', 'Aesch. Pers. '), (r'^Aesch\. Suppl\. ', 'Aesch. Supp. '), (r'^Aesch\. Th\. ', 'Aesch. Sept. '), (r'^(?:\[Aesch\.\]|Aesch\.) (?:PV|Pr\.|Prom\.) ', 'Aesch. PV '),
    (r'^Eur\. Ph\. ', 'Eur. Phoen. '), (r'^Eur\. Heracl\. ', 'Eur. Heracl. '), (r'^Eur\. Bacch\. ', 'Eur. Ba. '), (r'^Eur\. Tr\. ', 'Eur. Tro. '), (r'^Eur\. Suppl\. ', 'Eur. Supp. '), (r'^Eur\. Cycl\. ', 'Eur. Cyc. '),
    (r'^(?:\[Eur\.\]|Eur\.) Rhes?\. ', '[Eur.] Rh. '), (r'^Soph\. Ph\. ', 'Soph. Phil. '), (r'^Soph\. Tr\. ', 'Soph. Trach. '), (r' Kn\.', ' Kannicht'), (r'(?<=\d) R\.(?=$|[ ,;)])', ' Radt'),
    (r'(?<=Eur\. fr\. )([\d.–, a-z]+) K\.(?=$| \()', r'\1 Kannicht'),
    (r'^Anth\. Pal\.', 'AP'), (r'^Ap\. Rhod\.', 'A.R.'), (r'^Alexis(?= fr\.)', 'Alex.'), (r'^Diphil\. ', 'Diph. '), (r'^Arar(?:us|os) fr\.', 'Arar. fr.'), (r'^Alc\. [Cc]om\. fr\.', 'Alc. Com. fr.'),
    (r'^Crates [Cc]om\. fr\.', 'Crates fr.'), (r'^Plat\. [Cc]om\. fr\.', 'Pl. Com. fr.'), (r'^Strattis ', 'Stratt. '), (r'^Eubul\. ', 'Eub. '), (r'^Antiphon ', 'Antipho '), (r'^Agath(?:on|\.) fr\.', 'Agathon fr.'),
    (r'^Bacchyl\. (?:Epin\. )?(?=\d)', 'B. '), (r'^Bacch\. (?=\d)', 'B. '), (r'^Callim\. Hymn\. ', 'Call. Hymn. '), (r'^Call\. Hymn\. 1\.', 'Call. Jov. '), (r'^Call\. Hymn\. 2\.', 'Call. Ap. '), (r'^Call\. Hymn\. 3\.', 'Call. Dian. '),
    (r'^Call\. Hymn\. 4\.', 'Call. Del. '), (r'^Call\. Hymn\. 5\.', 'Call. Lav.Pall. '), (r'^Call\. Hymn\. 6\.', 'Call. Cer. '), (r'^Callim\. ', 'Call. '), (r'^Pind\. ', 'Pi. '), (r'^Σ Pind\. ', 'Σ Pi. '), (r'^Solon ', 'Sol. '),
    (r'^h\.Hom\. 2\.', 'h.Cer. '), (r'^h\.Hom\. 3\.', 'h.Ap. '), (r'^h\.Hom\. 4\.', 'h.Merc. '), (r'^h\.Hom\. 5\.', 'h.Ven. '), (r'^Hes\. Sc\.', '[Hes.] Sc.'), (r'^Theophr\. ', 'Thphr. '), (r'^Emped\. ', 'Emp. '),
    (r'^Dio Chrys\. (?:Or\. )?', 'D.Chr. '), (r'^D\. Chr\. ', 'D.Chr. '), (r'^D\. L\. ', 'D.L. '), (r'^D\. H\. ', 'D.H. '), (r'^D\. S\. ', 'D.S. '), (r'^Dion\. Per\. ', 'D.P. '), (r'^Joseph\. ', 'J. '), (r'^Hor\. Epist\. ', 'Hor. Ep. '),
    (r'(?<![\w.])X\. Hell\.', 'X. HG'), (r'(?<![\w.])Xen\. ', 'X. '), (r'(?<![\w.])X\. Symp\.', 'X. Smp.'), (r'(?<![\w.])D\. Ex\. ', 'D. Prooem. '), (r'(?<![\w.])Pl\. Menex\.', 'Pl. Mx.'), (r'^Pl\. Hp\. Ma(?:i)?\.', 'Pl. Hp.Ma.'), (r'^Pl\. Rep\.', 'Pl. R.'),
    (r'^Plutarch\. ', 'Plu. '), (r'(?<=[(; ])(?<!Ar\. )Plut\. ', 'Plu. '), (r'^\[Plut\.\] ', '[Plu.] '), (r'^\[Dem\.\] ', '[D.] '), (r'^\[Luc\.\] Dem\. Enc\.', '[Luc.] Dem.Enc.'), (r'^Luc\. Vit\. [Aa]uct\.', 'Luc. Vit.Auct.'),
    (r'^Luc\. D ?Meretr\. ', 'Luc. DMeretr. '), (r'^Luc\. Dial\. [Mm]eretr\. ', 'Luc. DMeretr. '), (r'^Mac\. ', 'Macar. '), (r'^Diogen\. ', 'Diogenian. '), (r'^Greg\. Cypr\. ', 'Greg. Cypr. '), (r'^St\. Byz\. ', 'St.Byz. '), (r'^Opp\. Hal\. ', 'Opp. H. '),
    (r'^Phot\. ([α-ω]{1,2}) (\d+) Theodoridis', r'Phot. \1 \2'), (r'^Gell\. NA ', 'Gell. '), (r'^Plin\. NH ', 'Plin. HN '), (r'^NT Luc\. ', 'Ev.Luc. '), (r'^Ev\. Luc\. ', 'Ev.Luc. '),
    (r'^\[Hippoc\.\] ', '[Hp.] '), (r'^Origen\. ', 'Orig. '), (r'^Long\. ', 'Longus '), (r'^Philo ', 'Ph. '), (r'^Ion TrGF ', 'Ion Trag. TrGF '), (r'^An\. Par\. ', 'An.Par. '), (r'^fr\. com\. adesp\. ', 'Com. adesp. fr. '),
    (r' \((?:Dübner|Duebner|Stallbaum|Schwartz|CPG|Gaisford|Perseus)[^()]*\)', ''), (r' \(Adler [^()]*\)', ''),
    (r' K\.-A\. \((?=\d)', ' K.-A. (= '), (r'\bN²', 'N.²'), (r'(\d)-(\d)', r'\1–\2'), (r'(\d[a-e])-([a-e])\b', r'\1–\2'), (r'(\d[a-e])-(\d)', r'\1–\2'),
] + REMPL
AUTEURS = sorted(set(sum(ORDRE_AUTEURS.values(), []) + ['Ar.', 'Σ Ar.', 'Σ Pi.', 'Σ Il.', 'Σ Eur.', 'Σ Soph.', 'Hes.', 'Pi.', 'Il.', 'Od.',
                 'h.Ap.', 'h.Cer.', 'h.Merc.', 'h.Ven.', 'h.Hom.', 'Batr.', 'AP']), key=len, reverse=True)
NON_TITRE = {'fr.', 'frr.', 'p.', 'pp.', 'col.', 's.v.', 'n°', 'test.', 'ap.', 'B', 'A', 'vol.', 'I', 'II', 'III', 'IV', 'Σᵇ', 'Kock',
             'K.-A.', 'Com.', 'Trag.', 'Lyr.', 'Mess.', 'Iun.', 'Bab.', 'Pont.', 'Hist.', 'FGrHist', 'Naber', 'Bekker', 'col', 'Epit.',
             'Attic.', 'Delph.', 'Sic.', 'Parth.', 'Prov.', 'adesp.', 'pop.', 'Cypr.', '(I,', 'Dionys.', 'vel'}
GRECQUE = re.compile(r'^[α-ω]{1,2}$')
FIXES = [('Luc. Trag. ', 'Luc. \\textit{Trag.} '),
         ('Ar.~\\textit{Byz.} Epit.', 'Ar.\\,Byz. \\textit{Epit.}'), ('Agatho \\textit{TrGF}', 'Agatho TrGF'),
         ('Antipho \\textit{Soph.} fr.', 'Antipho Soph. fr.'), ('Sall. Cat.', 'Sall. \\textit{Cat.}'),
         ('S.E. M.', 'S.E. \\textit{M.}'), ('Thphr. Char.', 'Thphr. \\textit{Char.}'), ('Ph. Mos.', 'Ph. \\textit{Mos.}'),
         ('Orig. Cels.', 'Orig. \\textit{Cels.}'), ('Ptol. Tetr.', 'Ptol. \\textit{Tetr.}'), ('Gal. PHP', 'Gal. \\textit{PHP}'),
         ('Gal. De simpl. med. temp. ac fac.', 'Gal. \\textit{De simpl.\\,med. temp.\\,ac fac.}'),
         ('Gal. De antid.', 'Gal. \\textit{De antid.}'), ('Thdt. HE', 'Thdt. \\textit{HE}'),
         ('Suet. Blasph.', 'Suet. \\textit{Blasph.}'), ('Ioann. Alex. Praec. Ton.', 'Ioann.\\,Alex. \\textit{Praec.\\,Ton.}'),
         ('Theoc. Ep.', 'Theoc. \\textit{Ep.}'), ('Greg. Cypr.~\\textit{M.}', 'Greg. Cypr. M.'),
         ('Hyp. Ar. Eccl.', 'Hyp. Ar. \\textit{Eccl.}'), ('Hyp. Soph. OT', 'Hyp. Soph. \\textit{OT}'),
         ('P.-L. Courier, Pamphlet des pamphlets', 'P.-L. Courier, \\textit{Pamphlet des pamphlets}'),
         ('(Quaest. conv.', '(\\textit{Quaest.\\,conv.}'), ('AP~', '\\textit{AP}~'), ('Bion, Epith. Achill. et Deid.', '[Bion] \\textit{Epith.\\,Achill.}'),
         ('\\textit{\\textit{AP}}', '\\textit{AP}'), ('Ar. Byz. Epit.', 'Ar.\\,Byz. \\textit{Epit.}'),
         ('Hyp. \\textit{Soph.\\,OT}', 'Hyp. Soph. \\textit{OT}'), ('Hyp. \\textit{Ar.\\,Eccl.}', 'Hyp. Ar. \\textit{Eccl.}'),
         ('(Quaest. Gr.', '(\\textit{Quaest.\\,Gr.}'), ('(Mor. ', '(\\textit{Mor.} '), ('(Simonide)', '(Simon.)'),
         ('R post Ar. Thesm.', 'R post Ar.~\\textit{Thesm.}')]


def norm_ref(ref):
    r = re.sub(r'\s+', ' ', ref.strip())
    for a, b in REMPL:
        r = re.sub(a, b, r)
    return r


def italiques(r):
    """met en italique le titre d'œuvre qui suit l'auteur (premier segment de la référence)"""
    for a in AUTEURS:
        if r.startswith(a + ' ') or r == a:
            reste = r[len(a):]
            if a in ('Il.', 'Od.', 'AP', 'Batr.') or a.startswith('h.'):
                return '\\textit{' + a + '}' + reste
            toks = reste.split(' ')
            k, titre = 1, []
            while k < len(toks) and toks[k] and not toks[k][0].isdigit() and toks[k] not in NON_TITRE \
                    and not GRECQUE.match(toks[k]) and not toks[k].startswith('(') and not toks[k].startswith('['):
                titre.append(toks[k])
                k += 1
            if titre and a not in ('Hsch.', 'Suid.', 'Phot.', 'Synag.', 'EM', 'Zonar.', 'Poll.', 'Ath.', 'Zen.', 'Diogenian.', 'Macar.',
                                   'Apostol.', 'Tosi', 'Hdt.', 'Th.', 'Thgn.', 'Paus.', 'Str.', 'Apollod.', 'D.L.', 'Stob.', 'Theoc.'):
                return a + ' \\textit{' + '\\,'.join(titre) + '}' + (' ' + ' '.join(toks[k:]) if k < len(toks) else '')
            return r
    return r


def tex_ref(r):
    """titres en italique (référence principale et références entre parenthèses), espaces insécables"""
    r = italiques(r)
    # source citante : « … ap. Arist. EN 6.4.5 », hors parenthèses
    m = re.match(r'^([^()]*? ap\. )([^()]+)$', r)
    if m and '\\textit' not in m.group(2):
        r = m.group(1) + italiques(m.group(2))
    for a, b in FIXES:
        r = r.replace(a, b)
    # parenthèses : (Σ Ar. Eq. 1263), (ap. Ath. …), (Phaethon) après un fragment tragique
    r = re.sub(r'\((?:ap\. )?([^()]+)\)', lambda m: '(' + ('ap. ' if m.group(0).startswith('(ap. ') else '') + italiques(m.group(1)) + ')', r)
    r = re.sub(r'(N\.²|Kannicht|Radt|Nauck) \(((?!ap\.|\\textit|Σ|Ath|Stob|Plu|Poll|Clem)[A-Z][^)\d]+)\)', r'\1 (\\textit{\2})', r)
    r = re.sub(r'^([^\s~]+\.) (?=fr\.)', r'\1~', r)
    r = re.sub(r' (?=(?:\*\*|\*|\[)?\d)', '~', r)
    r = re.sub(r'(?<=\.) (?=\\textit)', '~', r)
    r = re.sub(r'\] (?=\\textit)', ']~', r)
    r = re.sub(r'^(Hsch\.|Suid\.|Phot\.|Synag\.(?: Σᵇ)?)~?([α-ω]{1,2}) ', r'\1~\2~', r)
    r = re.sub(r'^(Hsch\.|Suid\.|Phot\.|Synag\.(?: Σᵇ)?) ([α-ω]{1,2})~', r'\1~\2~', r)
    r = re.sub(r' (K\.-A\.|Kock|Bergk|N\.²|R\.|DK|D\.-K\.|Meineke|Mein\.|Cunningham|V\.|W\.|Pf\.|Kannicht|Radt|PMG|Lobel–Page|Boeckh|Austin|Sauppe|Tittmann|Bekker|Sylb\.)', r'~\1', r)
    r = re.sub(r'(?<=[( ])(Hsch\.|Suid\.|Phot\.|Synag\.) ([α-ω]{1,2})~', r'\1~\2~', r)
    r = re.sub(r'^Crates \\textit', r'Crates~\\textit', r)
    r = r.replace('s.v. ', 's.v.~').replace('Tosi n° ', 'Tosi n°~').replace('n° ', 'n°~')
    return r


def cle_auteur(r, cat):
    if cat == 'aristophane':
        m = re.search(r'\bAr\. (\S+)', r)
        p = m.group(1) if m else 'fr.'
        return ORDRE_PIECES.index(p) if p in ORDRE_PIECES else 99
    best = None
    for i, a in enumerate(ORDRE_AUTEURS.get(cat, [])):
        if r == a or r.startswith(a + ' ') or r.startswith(a + '~'):
            if best is None or len(a) > len(ORDRE_AUTEURS[cat][best]):
                best = i
    if best is not None:
        return best
    for k, a in enumerate(ORDRE_GLOBAL):   # repli : ordre des autres catégories
        if r == a or r.startswith(a + ' ') or r.startswith(a + '~') or (a.endswith('.') and r.startswith(a)):
            return 100 + k
    print('AUTEUR NON CLASSÉ', cat, r, file=sys.stderr)
    return 999


def cle_tri(r, cat):
    nums = tuple(int(x) for x in re.findall(r'\d+', r)[:3])
    titre = re.split(r'\d', r, maxsplit=1)[0]
    return (cle_auteur(r, cat), titre, nums)


# ------------------------------------------------------------------ gloses d'Hésychius : sigles des sources ôtés
SIGLE = re.compile(r'(?<![\w᾽])[\[(]?(?:[vgASBrnHΣ]{1,3}\d+[A-Za-zΣ\d]*)(?:\((?:[vgASBrnHΣ]{1,3}\d+[A-Za-zΣ\d]*)\))?(?:Σ)?[\])]?(?![\w])')


def net_hsch(c):
    c = c.replace('*', '').replace('⌊', '').replace('⌋', '')
    c = re.sub(r'\s*\.\s\.\s*\)', ' §§)', c)                 # « (ζ 44 . .) » : et ailleurs
    c = re.sub(r'\[(?:[νπομ]+\d+)\]', '', c)                  # [νπομ5]
    c = re.sub(r'\((?:[gAS][α-ω]+\d+)+\)', '', c)             # (gαψο5Sαψο16)
    c = re.sub(r'\s*\(Σ\)', '', c)
    c = re.sub(r'\s+Σ$', '', c)
    prev = None
    while prev != c:
        prev = c
        c = SIGLE.sub('', c)
    c = re.sub(r'\(\s*\)', '', c)
    c = re.sub(r'\s+([,.;·)])', r'\1', c)
    c = re.sub(r'\s{2,}', ' ', c).strip()
    return c.replace(' §§)', ' . .)').replace('§§)', ' . .)')
