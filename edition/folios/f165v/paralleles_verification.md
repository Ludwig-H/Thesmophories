# f165v (vv. 252–293) — vérification des *loci paralleli*

Contrôle exhaustif du registre `edition/folios/f165v/paralleles.tex` (22 nov. 2026), en cours. Chaque
parallèle (entrée principale et témoin fusionné « idem ») est retrouvé dans sa source et contrôlé :
(1) référence (auteur, œuvre, livre, vers ou section, numéro d'article des lexiques), (2) texte grec (ou
latin) cité, (3) pertinence pour le lemme.

## Méthode

- **Textes TEI** (Perseus, First1KGreek, Perseus latin ; index `outils/corpus/`) : chaque fragment de la
  citation imprimée (séparateurs « … », « / », « — ») est localisé dans le fichier TEI, mots exacts
  (accents et esprits compris, grave = aigu), et la ponctuation intérieure est comparée ; les jalons du
  début et de la fin (vers, livre, chapitre, section ; pages de Stephanus, de Casaubon, de Bekker, de
  l'édition de Plutarque) sont confrontés à la référence imprimée. Les cas non concordants sont repris un à
  un. Les textes latins qui manquaient au corpus (Apulée, Aulu-Gelle, Cicéron, Horace *Ep.*, Lucrèce,
  Martial, Ovide *Fast.* et *Her.*, Plaute *Curc.*, *Merc.*, *Most.*, Stace *Ach.*, Suétone *Cal.*) ont été
  pris chez Perseus (`canonical-latinLit`, dans `.sources/web/latin_perseus/`). Scripts :
  `.travail/f165v_lp_verif/` (`items.py`, `verif_auto.py`, `revue.py`, `v2.py`, `voir.py`).
- **Les *Thesmophories*** : les vers repérés dans le TEI de Perseus (numérotation de Hall–Geldart) sont
  convertis dans la numérotation usuelle (`edition/donnees/concordance_vers.tsv`, CONVENTIONS § 5) avant
  comparaison avec la référence imprimée.
- **Hésychius** : glose de l'édition Latte–Hansen–Cunningham (texte décodé, numéro et page).
- **PDF à couche texte native** (Photius de Theodoridis, PCG de Kassel–Austin, *Synagoge* de Cunningham…) :
  comparaison graphème par graphème, diacritiques compris (`v2.py`).
- **Éditions numérisées** (OCR d'archive.org : Dübner, Kock, CPG, Adler, Pollux, Nauck, Bergk, Eustathe…) :
  lecture de la page sur l'image (`voir.py` découpe la zone de la citation).
- Corrections portées directement dans `paralleles.tex`, journalisées dans
  `.travail/f165v_lp_verif/corrections.json`. **Attention** : le registre est engendré par
  `.travail/f165v_lp_redac2/rediger.py` ; une nouvelle génération effacerait ces corrections tant qu'elles
  ne sont pas reportées dans le plan (`plan.py`) et les collectes.

## Résultats par vers

### v. 252 (3 articles ; 30 parallèles)

Tout retrouvé. Contrôles notables : Zen. 4.79 (CPG I, image) ; Tosi n° 433 ; Suid. φ 511 (Adler IV
p. 743, image) ; Alciphr. 2.12 Schepers (III 15 de l'ancienne numérotation, notée dans le TEI) ; D. 42.22.
Correction :

- **Pl. *La.* 200b** (référence) → 200b–c (δεῖσθαι μαθεῖν est en 200c).

### v. 253 (5 articles ; 83 parallèles + 3 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Dübner p. 84 (Σ *Nub.* 70), 249 (Σ *Lys.* 51, entre parenthèses
chez Dübner), 257 (Σ *Lys.* 645), 268 (Σ *Thesm.* 689), 271 (Σ *Thesm.* 1044), 276 (Σ *Ran.* 46) ; Adler I
p. 235 (Suid. α 2657 : Κωμαστῇ), p. 506 (γ 34), Adler III p. 192 (κ 2460 : γαλῆ ; le TEI porte τὀν),
p. 503–504 (ξ 169), p. 589 (ο 929) ; CPG I p. 56 (Zen. 2.93 : l'édition imprime la coquille χιτώντον,
non reproduite), p. 336 (Plu. *Prov. Alex.* 101, numéro en marge) ; CPG II p. 197 (Macar. 6.65), p. 338
(Apostol. 5.25) ; Gaisford p. 126 (*Prov. Coisl.* 64) ; Bethe II p. 69 (Poll. 7.65, Araros fr. 4 Kock :
κροσωτούς, « que d'autres écrivent au lieu de κροκωτούς ») et p. 67 (Poll. 7.55) ; Dindorf (Poll. 4.117) ;
Kock I p. 746 (Theopomp. fr. 52) ; PCG III.2 p. 171 (Ar. fr. 305.4) ; Érasme, *Adages* I ii 72 (n° 172).
Juv. 6, O 22–23 (= 388O–389O du TEI de Perseus) ; Lys. 219–220 (vers dit puis répété par Calonice) ;
Cic. *Har.* 44 (la virgule après fasceolis est séparée du mot par une note dans le TEI). Corrections :

- **Ar. *Lys.* 44** → 43–44 ; **Ar. *Thesm.* 941** → 941–942 ; **Ar. *Thesm.* 1044** → 1043–1044 ;
  **Ar. *Ran.* 46** → 45–46 ; **Ar. *Eccl.* 332** → 331–332 (références : la citation commence au vers
  précédent ou finit au suivant).
- **Cratin. fr. 40 K.-A.** (référence, citation) : la source est Macrobe, *Sat.* 5.21.6 (PCG IV p. 142 ;
  Kock I p. 23), non Athénée (le texte de Gulick l'insère en 11.475a d'après Macrobe) ; texte de K.-A.
  rétabli : τίν᾽ εἶχε (et non εἶχεν).
- **Σ Ar. *Ran.* 46** (citation) : la glose κροκωτῷ, γυναικείῳ ἐκ πήνης ἐνδύματι est entre crochets chez
  Dübner ; crochets rétablis.
- **Clem. Al. *Paed.* 2.10** (référence) → 2.10.109 (section de Stählin).
- **Apul. *Apol.* 13** (citation) : tragoedi[i] syrmate (Helm supprime le second i).
- **« Babr. fr. (Crusius, append. 3.1.39) »** (référence) → Ignat. Diac. *Tetrast.* 1.39 Crusius (= Babr.
  32) : tétrastique iambique d'Ignace le Diacre, imprimé dans le Babrius de Crusius (1897, p. 279), et non
  un fragment de Babrius.

### v. 254 (4 articles ; 60 parallèles + 2 témoins fusionnés)

Tout retrouvé. Contrôles notables : Crates fr. 2 K.-A. (PCG IV p. 86, où Bergk rapproche déjà *Thesm.* 254) ;
Pherecr. fr. 73 K.-A. (PCG VII p. 137) ; Phoenicid. fr. 4 K.-A. (PCG VII p. 391) ; Ar. fr. 325 K.-A.
(PCG III.2 p. 180) ; Phot. π 1113–1114 (Theodoridis III p. 256, couche texte native) ; *Synag.* π 829
(Cunningham p. 425, image) ; Σ *Thesm.* 254 (Dübner p. 266, image) ; Hsch. π 3096 ; Tosi n° 305 (l'OCR du
Drive porte « alet » ; l'image porte olet) et n° 2095 (image) ; Gell. 11.6.1 ; Plaut. *Most.* 273. Corrections :

- **Crates fr. 2 K.-A.** (référence) : Ath. 15.690d (et non 690e), comme K.-A.
- **Pherecr. fr. 67 Kock** (référence, citation) → fr. 73.5 K.-A. (= 67.5 Kock), texte de K.-A. : τράγηι.
- **Phoenicid. fr. 4.1 K.-A.** (référence) → 4.1–2 (ἑταιρεῖν est au v. 2) ; source précisée : Stob. 3.6.13
  (Hense III p. 282).
- **Ar. fr. 325 K.-A.** (citation) : τούτωι (iota adscrit de K.-A.).
- **Ar. *Ran.* 338** → 337–338 ; **X. *Smp.* 2.3–4** → 2.3 ; **Plu. *Dem.* 8.3–4** → 8.3 (références).
- ***Synag.* π 829** (citation) : Cunningham imprime ἀναγωγός (la forme ἀνάγωγος est la correction de
  Kock) ; leçon de l'édition rétablie, avec *sic*.

### v. 255 (6 articles ; 44 parallèles + 3 témoins fusionnés)

Tout retrouvé. Contrôles notables : Σ *Nub.* 635 (Dübner p. 112) et Σ *Vesp.* 30 (entre parenthèses chez
Dübner), images ; Poll. 7.67 (Bethe II p. 71, image) ; Ar. fr. 332 et 664 K.-A. (PCG III.2 p. 183–185 et
344, images) ; *Synag.* σ 261 (Cunningham p. 447, image), Phot. σ 639 (Theodoridis III p. 405) ; Hes. *Op.*
76 (vers athétisé, entre crochets dans le TEI comme dans la citation) ; Hes. *Th.* 574 ἀργυφέῃ (le TEI omet
l'iota souscrit). Corrections :

- **Ar. fr. 332 K.-A. (= 320 Kock ; Poll. 7.95 ; Clem. Al. *Paed.* 2.12)** (référence, citation) : la citation
  reproduisait la liste en prose de Clément sous le numéro de K.-A. ; or K.-A. impriment au v. 4 στρόφον
  (Poll. 7.95, codd. BC), στρόφιον étant la leçon de Clément (*Paed.* 2.12.124) et de Poll. 5.96. Entrée
  refaite : fr. 332.4 K.-A. μύρον, κίσηριν, στρόφον, ὀπισθοσφενδόνην (στρόφιον Clem., Poll. 5.96).
- **Ar. fr. 664 K.-A.** (citation) : K.-A. impriment ᾽ξέπιπτεν ; ἐξέπιπτεν (Pollux) passe au micro-apparat.
- ***Synag.* σ 261** (citation) : la *Synagogè* donne aussi la citation de *Lys.* 931 (τὸ στρόφιον ἤδη
  λύομαι) ; le micro-apparat la présentait à tort comme une addition de Photius et de la Souda.
- **Ar. *Vesp.* 1158** (référence) → 1157–1158.

### v. 256 (3 articles ; 36 parallèles + 2 témoins fusionnés)

Tout retrouvé. Contrôles notables : Σ *Nub.* 497 (Dübner p. 104, image) ; Apollod. Com. fr. 19 K.-A. (PCG
II p. 515, image) ; Harp. s.v. ἀμφιδέαι ; Hsch. π 1865 (β⟨ρ⟩ακ[κ]ία, signes de l'éditeur) ; Stat. *Ach.*
(TEI latin ajouté). Corrections (références) :

- **Eur. *Ba.* 938** → 937–938 ; **Stat. *Ach.* 1.325–329** → 1.326–329 (iniecitque sinus est le v. 326) ;
  **Apollod. Com. fr. 19.2 K.-A.** → 19.1–2 (les deux vers sont cités).

### vv. 257–258 (art. « ἡδὶ … φορῶ », 257 : 4 articles ; 65 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Poll. 2.35 (Bethe I p. 92 : ἔλεγον δὲ καὶ κεφαλὴν περίθετον, ὡς
Ἀριστοφάνης), Eust. 1280.63 (van der Valk IV p. 657–658), Poll. 7.66, 7.179, 10.192 (Bethe II) ; Phot. π
690 et ο 743 (Theodoridis III), κ 541 (Theodoridis II : †κεκρύφαντον†, σαβ{β}ακάθιον, conforme à l'« idem »
sous *Synag.* κ 260) ; *Synag.* κ 260 (Cunningham p. 296) ; Eup. fr. 170 K.-A. (PCG V) ; Antiph. fr. 187
K.-A. (PCG II p. 416) ; Diog. Ath. fr. 1 N.² (TGF² p. 776) ; Phoenix fr. 1 Powell (cité par Gow, *Theocritus*
II p. 314). Corrections :

- ***Il.* 22.469** → 22.468–469 ; **Eur. *Ba.* 929** → 928–929 ; **Eur. *Hec.* 924** → 923–924 (références).
- **Clem. Al. *Paed.* 3.2, 3.3, 3.4** (références) → 3.2.5, 3.3.23–24, 3.4.26 (sections de Stählin).
- **Antiph. fr. 187 K.-A.** (citation) : κρωβύλους (K.-A., Theodoridis), non κροβύλους.
- **Eup. fr. 170 Kock** (référence) → fr. 170 K.-A. (= 170 Kock).
- **Phoenix Coloph. fr. 1 (Ath. 12.530e–f)** (référence) → fr. 1.24 Powell (Ath. 12.531a) : le poème occupe
  530e–531a, le vers cité est en 531a (jalons de Gulick) ; numéro de vers d'après Gow (fr. 1.20 Powell =
  τὰ δ᾽ ὄλβι᾽ ἡμέων …, quatre vers plus haut).
- **« Diogenes Trag., Semele »** (référence, citation) → Diog. Ath. fr. 1.1–2 N.² (*Semele* ; Ath. 14.636a) ;
  coupe du vers rétablie.
- **IG II² 1524, 5** (référence) : l'inscription n'a pu être consultée (PHI inaccessible) ; la citation est
  exacte chez Theodoridis (III p. 190, testimonia de Phot. π 518), désormais indiqué comme source
  (« ap. Theodoridis »). À contrôler sur IG si possible.

### v. 258 (2 articles ; 53 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Poll. 2.30–31 (Bethe I p. 90), 10.170 (Bethe II) ; Σ *Thesm.* 258
(Dübner p. 266, avec Aristomen. fr. 5) ; Hypoth. *Eccl.* I (Hall–Geldart II p. 15) ; Apostol. 14.29 (CPG II
p. 614) ; Tosi n° 303 (le lemme grec est bien Λύχνου ἀρθέντος γυνὴ πᾶσα ἡ αὐτή) ; Kock I p. 590 (Ar. fr.
dub. 898) ; PCG II (Aristomen. fr. 5), III.2 p. 115 et 183 (Ar. fr. 187, 332), IV (Cratin. fr. 304, 398) ;
Phot. π 862 (Theodoridis III p. 229) ; Plb. 3.78.2–3 et Suid. ε 2534 ; Suet. *Cal.* 11.1 ; Mart. 6.12.1, 12.23.1.
Corrections :

- **Ar. fr. 181 Kock** (référence) → fr. 187 K.-A. (= 181 Kock) ; K.-A. y notent que Brunck rapprochait déjà
  la κεφαλὴ περίθετος d'Agathon.
- **Ar. fr. 321 Kock** (référence, citation) → fr. 337 K.-A. (= 321 Kock), texte de K.-A. : ὅσ᾽ ἦν περίεργ᾽
  (ὅσα περίεργ᾽ est celui de Kock).
- **Ar. fr. 898 Kock** (référence) → fr. dub. 898 Kock (Kock le range parmi les ἀμφισβητήσιμα).
- **Cratin. fr. 282 Kock** (référence, citation) → fr. 304 K.-A. (= 282 Kock) ; οὖν, supplément de Meineke
  imprimé par Kock, n'est pas dans l'*Etymologicum* : retiré.
- **Cratin. fr. 319 Kock** (référence, citation) → fr. 398 K.-A. (= 319 Kock), texte continu de l'extrait de
  Darmstadt : πονηροὺς ἀνθρώπους πηνηκίζων ἐξαπατᾶι (sans la lacune métrique de Kock).
- **Aristomen. fr. 5 Kock** (référence) → fr. 5 K.-A. (= 5 Kock).
- **Apostol. 14.29** (micro-apparat) : Apostolius a τριχαστή et garde la fin (… τὸ δὲ πηνίκην καλοῦσι) ;
  seul ἔνθεν καὶ πηνηκίζειν τὸ ἀπατᾶν manque.
- Références : **Ar. *Ach.* 439** → 438–439 ; **Clem. Al. *Paed.* 3.11** → 3.11.63 ; **Ath. 10.415a** →
  415a–b ; **Plu. *Mor.* 144e** → 144e–f.

### vv. 259–260 (4 articles ; 38 parallèles)

Tout retrouvé. Contrôles sur l'image : Σ *Thesm.* 259 (Dübner p. 266), Σ *Ran.* 47 (p. 276) et 541 (p. 292) ;
Érasme, *Adages* I i 94. X. *HG* 2.3.31 (le contrôle automatique avait échoué sur une particularité du
balisage : texte conforme). Correction :

- **Hsch. κ 3214** (citation) : point après πεποιημένον (Latte).

### v. 261 (4 articles ; 33 parallèles + 2 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Adler II p. 198 (Suid. ε 135), III p. 136 (κ 1809, βάθριον), IV p. 575
(τ 812) ; Dübner (Σ *Lys.* 113, 1162 ; Σ *Thesm.* 261, 656 ; Σ *Eccl.* 536) ; Bethe II (Poll. 7.53, 10.33) ;
Theodoridis II (Phot. ε 63, ε 977, κ 787) et III (π 280, π 708, couche native) ; PCG II (Anaxil. fr. 34), III.2
(Ar. fr. 332), IV p. 195 (Cratin. fr. 148) ; van der Valk III p. 608 (Eust. 976.13–15 : la numérotation de
Rome concorde, διήκει ouvre la l. 15). Eur. *Hel.* 663–665 (λέγε puis λέξον) gardé : il illustre l'alternance
présent/aoriste de l'impératif (λάβ᾽ 261, λάμβανε 262). Corrections :

- **Ar. fr. 332 K.-A.** (référence, citation) → fr. 332.8 K.-A., texte de K.-A. : κύφωνα, βάραθρον, ἔγκυκλον,
  κομμώτριον (χιτῶνα est la leçon de Pollux, κιθῶνα celle de Clément).
- **Cratin. fr. 137 Kock** (référence) → fr. 148 K.-A. (= 137 Kock).
- **Suid. ε 135** (citation) : φέρ᾽ ἔγκυκλον τουτὶ λάμβαν᾽, sans ponctuation après ἔγκυκλον (Adler).
- **Hsch. π 1765** (citation) : περίνησ[σαι]α, avec les crochets de l'éditeur (« περίνησσαια »).
- **Anaxil. fr. 34 K.-A.** (citation) : coupe des deux vers rétablie.
- **Eust. 976.13–15** (citation) : ὁ Κωμικός, Φησὶ γοῦν (texte de van der Valk).
- **Ar. *Eccl.* 536** (référence) → 535–536.

### v. 262 (2 articles ; 47 parallèles + 3 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Σ *Nub.* 151 (Dübner p. 88) et Σ *Thesm.* 734 ; Poll. 7.92, 7.93, 7.94
(Bethe II p. 78 ; §§ vérifiés d'après les chiffres de la marge) ; Tosi n° 1625 ; PCG V (Eub. fr. 29) et VII
p. 185–186 (Pherecr. fr. 162) ; Theopomp. fr. 52 Kock et Suid. π 1080 (déjà contrôlés au v. 253) ; Zen. 3.36,
Diogenian. 8.49, Hdt. 6.1.2. Corrections :

- **Pherecr. fr. 153.4–6 Kock (Ath. 8.364b)** (référence) → fr. 162.7–9 K.-A. (= 153.4–6 Kock ; Ath. 8.364c) :
  K.-A. réunissent les fr. 152 et 153 de Kock ; les vers cités sont en 364c.
- **Eub. fr. 30 Kock** (référence) → fr. 29 K.-A. (= 30 Kock).
- **Σ Ar. *Nub.* 151** (citation) : la scholie est entière entre crochets chez Dübner ; crochets rétablis.

### v. 263 (2 articles ; 41 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Suid. χ 7 (Adler IV p. 779) ; Σ *Thesm.* 263 (Dübner p. 266) ; Apostol.
11.34b, 15.57 (CPG II) ; Tosi n° 1626 (le grec μηδὲ ὑπὲρ τὸν πόδα ἔστω τὸ ὑπόδημα est cité dans le commentaire
du n° 1626, dont le lemme est Eundem calceum omni pedi inducere : renvoi exact) et n° 2192 ; Érasme III vi 67 ;
PCG VII p. 180 (Pherecr. fr. 155). *Thesm.* 200–201 : σύ γ᾽ (Hall–Geldart ; le TEI porte οὐ, cf. f162v).
Corrections (références) :

- **Ar. *Lys.* 414–419** → 416–419.
- **Pherecr. fr. 145.3–5 Kock ([Plut.] *Mus.* 1141f)** → fr. 155.3–5 K.-A. (= 145.3–5 Kock ; [Plut.] *Mus.* 1141e).

### v. 264 (2 articles ; 22 parallèles)

Tout retrouvé. Contrôles sur l'image : Σ *Plut.* 827 et 1135 (Dübner). Aesch. *Sept.* 650 : vers athétisé
(entre crochets dans la citation comme dans le TEI). Correction :

- **Soph. *El.* 256** (référence) → 256–257 (σύγγνωτε est au v. 257).

### v. 265 (3 articles ; 59 parallèles + 6 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Dübner (Σ *Ach.* 408, Σ *Nub.* 184 et 218, Σ *Vesp.* 1475 entre
parenthèses, Σ *Thesm.* 277) ; Dindorf (Poll. 4.128–129) ; Adler II p. 540 (Suid. ει 281, 289) ; Cunningham
(*Synag.* ε 154, 204) ; Theodoridis II (Phot. ε 418, 1294) ; Smith, *Scholia in Aeschylum* I p. 40 et 46
(Σ *Cho.* 973, Σ *Eum.* 64b) ; TrGF 5 (Eur. fr. 311 et 671 K.) ; DCLP 64374 (texte de la DCLP). Σ Soph. *Aj.*
346 : ἵνα (le TEI porte ἴνα). Corrections :

- **Eur. fr. 310** (référence) → fr. 311 K. (= 310 N.²) : le n° 310 était celui de Nauck (TEI), que Kannicht
  attribue à un autre fragment ; Kannicht rapproche lui-même *Eq.* 1248–1249.
- **Eur. fr. 671** (référence, citation) → fr. 671 K. (même numéro chez Nauck) ; χρή en fin de vers.
- **« Epiced. ap. BKT 5(1) p. 84 »** (référence) → Epiced. (DCLP 64374, fr. 1, col. i) : texte contrôlé dans
  la DCLP ; la page de BKT, que la DCLP rattache aux n° VI et IX du volume, n'a pu être vérifiée.
- **Σ Ar. *Nub.* 184** (citation) : phrase entre crochets chez Dübner ; crochets rétablis.
- **Poll. 4.128** (citation) : ἐπὶ ξύλων, ὑψηλὸν βάθρον (virgule de Dindorf).

### vv. 266–267 (7 articles ; 62 parallèles + 2 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Σ *Thesm.* 266 (Rutherford II, glose interlinéaire ὁ Μνησίλοχος) et 268
(Dübner p. 266) ; App. Prov. 1.88 (CPG I p. 392 : φοιτᾷ ; le TEI porte φοιτᾶ) ; Tosi n° 2183 (les barres
obliques ἀπὸ πώγωνος φιλόσοφοι / σοφοί / σοφισταί sont de Tosi) ; PCG II (Arar. fr. 17), IV p. 98 (Crates fr.
24, où K.-A. rapprochent *Eccl.* 149), V (Eup. fr. 116) ; Hsch. γ 1015–1016 ; Men. *Mon.* 27 Jäkel (= 26
Meineke, noté dans le TEI). Corrections :

- **Arar. fr. 17 Kock** (référence, citation) → fr. 17 K.-A. (= 17 Kock), texte de K.-A. : ὅπως τε … καιρὸς ἦι
  (ὅπως δέ est la correction de Meineke imprimée par Kock).
- **Eup. fr. 95 Kock** (référence) → fr. 116 K.-A. (= 95 Kock).
- **Quint. *Inst.* 11.3.91** (citation) : tremula vel effeminate voce (Butler, seule édition consultable ;
  « effeminata » venait de la citation de Kock).
- Références : ***Thesm.* 862–863** → 862 (un seul hémistiche cité) ; ***Av.* 829–831** → 830–831 ; **Plu.
  *Caes.* 10.2–3** → 10.3 ; ***Nub.* 489** → 489–490.

### v. 268 (3 articles ; 44 parallèles + 1 témoin fusionné)

Tout retrouvé. Contrôles sur l'image : Zonaras col. 459–460 Tittmann ; Phot. α 2691 (Theodoridis I) ; PCG II
p. 98 (Alex. fr. 138), IV p. 125 (Cratin. fr. 6), V (Diocl. fr. 4) ; DCLP 62477, col. 43 (Philodème : εἰς
γυναικισ[μόν, ὅπερ Ἀγ]άθωνος … κωμικοὶ κα[τηγοροῦσιν]) ; Phot. π 877 (Theodoridis III) ; Hsch. π 2266. Corrections :

- **Cratin. fr. 6 Kock** (référence, citation) → fr. 6 K.-A. (= 6 Kock) ; ponctuation de K.-A. (ἅλμην, οἷ᾽ ἄττα
  βαΰζει;).
- **Alex. fr. 133.5 Kock (Ath. 7.322c)** (référence, citation) → fr. 138.5 K.-A. (= 133.5 Kock ; Ath. 7.322d) ;
  τῶι σιλφίωι (iota adscrit de K.-A.).
- **Diocl. Com. fr. 4 Kock** (référence) → fr. 4 K.-A. (= 4 Kock).
- **Pl. *R.* 3.395d–e** (référence) → 3.395d.

### vv. 269–270 (6 articles ; 47 parallèles)

Tout retrouvé. Contrôles sur l'image : Σ *Eccl.* 155 et Σ *Lys.* 917 (Dübner) ; Phot. μ 147 (Theodoridis II) ;
Apostol. 12.98 (CPG II) ; Tosi n° 437. Corrections :

- **Phot. s.v. μὰ τὼ θεώ (Naber I, p. 409)** (référence, citation ; deux occurrences) → Phot. μ 147, texte de
  Theodoridis (τὴν Κόρην).
- **Ar. *Av.* 439–440** (citation) : seul le v. 439 était cité (identique au v. 263) ; le v. 440 (ἢν μὴ
  διάθωνταί γ᾽ …), qui porte le parallèle avec ἤν γε μή, est ajouté.
- Références : ***Thesm.* 277** → 277–278 ; **Eur. *Med.* 746–749** → 746–748.

### v. 271 (2 articles ; 38 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles notables : Suid. ο 388 et π 753 ; Kock I p. 140 et PCG IV (Crates fr. 38 K.-A.) ;
Zen. 5.62–63, Diogenian. 7.32 ; Hsch. μ 1301, π 388–390 ; *Thesm.* 650–651 (κακοδαίμων ἐγώ est la fin du
v. 650). Σ Pi. *P.* 4.106c (les μέλισσαι, prêtresses de Déméter) gardé en P1 : il éclaire le proverbe « l'âne
parmi les abeilles » (Crates, Diogenian.) appliqué à l'homme parmi les Thesmophoriazuses. Correction :

- **Crates fr. 36 Kock** (référence) → fr. 38 K.-A. (= 36 Kock).

### v. 272 (3 articles ; 42 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Suid. π 356 (Adler IV p. 34) et χ 535 (p. 828) ; Σ *Ran.* 100 et 311,
Σ *Lys.* 1124 (Dübner) ; Rutherford II p. 462 (Σ *Thesm.* 272). Eur. fr. 480, 484, 487, 839, 877, 941, 985, 1023
N.² (numérotation de Nauck, TEI). Clem. Al. *Strom.* 5.14.114 : référence exacte (Stählin) ; le TEI de Perseus
fond les chapitres 13 et 14 du livre V. Correction :

- **Σ Ar. *Thesm.* 272** (référence, citation) : la leçon ἐκ σοφῆς Μελανίππης est celle de R (Rutherford II
  p. 462) ; Dübner imprime ἐκ τῆς Μελανίππης : source et variante désormais indiquées ; le témoin Σ *Lys.*
  1124 porte chez Dübner le numéro 1125.
