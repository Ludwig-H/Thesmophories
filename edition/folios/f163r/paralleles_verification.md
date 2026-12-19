# f163r (vv. 43–79) — vérification des *loci paralleli*

Contrôle exhaustif du registre `edition/folios/f163r/paralleles.tex` (21 nov. 2026), en cours. Chaque
parallèle (entrée principale et témoin fusionné « idem ») est retrouvé dans sa source et contrôlé :
(1) référence (auteur, œuvre, livre, vers ou section, numéro d'article des lexiques), (2) texte grec (ou
latin) cité, (3) pertinence pour le lemme.

## Méthode

- **Textes TEI** (Perseus, First1KGreek, Perseus latin ; index `outils/corpus/`) : chaque fragment de la
  citation imprimée (séparateurs « … », « / », « — ») est localisé dans le fichier TEI, mots exacts
  (accents et esprits compris, grave = aigu), et la ponctuation intérieure est comparée ; les jalons du
  début et de la fin (vers, livre, chapitre, section ; pages de Stephanus, de Casaubon, de Bekker, de
  l'édition de Plutarque) sont confrontés à la référence imprimée. Les cas non concordants sont repris un à
  un. Scripts : `.travail/f163r_lp_verif/` (`items.py`, `verif_auto.py`, `revue.py`).
- **Hésychius** : glose de l'édition Latte–Hansen–Cunningham (texte décodé, numéro et page).
- **Éditions numérisées** (OCR d'archive.org, PDF du Drive) : lecture de la page (image ; couche texte
  native quand elle existe).
- Corrections portées directement dans `paralleles.tex`, journalisées dans
  `.travail/f163r_lp_verif/corrections.json`. **Attention** : le registre est engendré par
  `.travail/f163r_lp_redac/rediger.py` ; une nouvelle génération effacerait ces corrections tant qu'elles
  ne sont pas reportées dans le plan (`plan.py`) et les collectes.

## Résultats par vers

### v. 43 (articles 43–45, 43–48, 43 ; 8 articles ; 79 parallèles + 6 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Adler II p. 493 (Suid. ε 3997) et Tittmann col. 941 (Zonaras) ;
Bergk, PLG⁴ III p. 57 (Alcm. fr. 60 ; n° 89 PMG d'après Sommerstein 1994 ad 43–50) ; Jan, *Musici
scriptores*, Suppl. p. 24 (péan de Liménios, avec les voyelles redoublées de l'inscription : ἀελλωῶν,
Νηηρέως, οεῖδμ᾽) et p. 48–49 (Mésomède) ; Migne, PG 66 col. 1594–1595 (Synésios, *Hymne* III 72–83 ;
Κρανααὶ sic) ; Dübner p. 264 (Σ 43 ἐπεχέτω) et p. 309 (Σ *Ran.* 1309) ; CPG I p. 14, 62, 186 et CPG II
p. 389 (Apostol. 6.88d) ; Érasme, LB II 178 A et 601 B–C ; Tosi n° 1702 ; Theodoridis III (Phot. ν 190).
Arist. *HA* 542b (Simonide) confirmé par LSJ (ἀλκυόνειος, εὐδιεινός : 542b5–6). Dans Σ Eur. *Hec.* 533
(Dindorf, *recentiora*), le n° 536 du TEI est un numéro d'ordre : la scholie est bien sous « 533. νήνεμον ».
Ar. *Av.* 1397 : ἀνέμων juste (Perseus imprime ἀνεμων). Corrections :

- **Suid. ε 3997** (citation) : texte d'Adler rétabli (Ἐχέτω: κρατείτω … νήνεμος αἰθήρ· κῦμα …) ; la
  citation suivait la ponctuation de Bekker et ajoutait des guillemets.
- **Alcm. fr. 60 Bergk** (citation) : ὀϊωνῶν (Bergk, image agrandie), non οἰωνῶν.
- **Luc. *Trag.* 129–133** (référence) → 129–132 : la citation s'arrête à βαίνει δαίμων (v. 132).
- **Verg. *Aen.* 4.522–527** (référence) → 4.522–525 : vv. 526–527 non cités.
- **Zen. 3.17** (citation) : θηρᾷς: … ἀνοήτως τι ποιούντων (CPG I p. 62) ; « ; » et « τὸ » venaient du
  TEI First1KGreek.
- **Zen. 1.39** (citation) : ἐρέσσειν: (CPG I p. 14), non « ; » (même origine).
- **Σ Ar. *Ran.* 1309** (citation) : le crochet de Dübner ne se ferme qu'après la phrase suivante, non
  citée : « κυμάτων. …] ».
- Pertinence : faible mais signalée comme telle (P1) pour Zen. 1.38 et Érasme I.iv.85 (« parler au vent »)
  sous νήνεμος αἰθήρ ; gardés.

### v. 44 (2 articles ; 35 parallèles + 1 témoin fusionné)

Tout retrouvé. Contrôles notables : Synag. κ 263 (Cunningham p. 296), Suid. κ 1278–1281 (κ 1278 :
lemme seul, Κελαδείτω), Hsch. κ 2130 sur l'image (Latte II p. 579), Eur. *HF* 678–679 (ἀοι-/δὸς
κελαδεῖ, coupe du mot dans Perseus), Pratinas chez Athénée (texte de Gulick). Corrections :

- **Aesch. *PV* 1048–1049** (référence) → 1048–1050 (ἄστρων διόδους, v. 1050).
- ***Od.* 2.420–421** (référence) → 2.421.
- **Ar. *Ran.* 384–385** (référence) → 385 ; **Ar. *Ran.* 1525–1527** → 1526–1527.
- **Pratin. ap. Ath. 14.617c** (référence) → 14.617d : dans l'édition citée (Gulick), ἐμός, ἐμὸς ὁ Βρόμιος
  suit immédiatement le jalon 617d.
- **Hsch. κ 2130** (citation) : κελαδων sans accent, comme l'imprime Latte (lemme d'accentuation douteuse,
  cf. son apparat).

### v. 45 (5 articles ; 84 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Dübner p. 294 (Σ *Ran.* 665, l. 44–47) et p. 264 (Σ 45) ; Stallbaum II
p. 19 (Eustathe) ; Adler I p. 479 (Suid. β 370, 372, 375 : ἢ τὸ βησίον, le TEI porte ἡ par erreur) ; CPG II p. 539
(Apostol. 11.92) et p. 650 (15.85b, centurie XV) ; Érasme, LB II 605 F – 606 A (*Adag.* 2.6.71) ; Tosi n° 2072 ;
PCG VII p. 451 (Pl. Com. fr. 46) ; Nauck² p. 21 (Aesch. fr. 57). Theodoridis III p. 303 (Phot. π 1543) et
Cunningham p. 154 (*Synag.* γ 50) sur la couche texte native. Plaut. *Pseud.* 365 (parties b–d du vers dans le
TEI). Corrections :

- **Ar. *Ran.* 1285–1289** (référence) → 1285–1288.
- **Pl. Com. ap. Ath. 15.666d** (référence) → Pl. Com. fr. 46.9–10 K.-A. ap. Ath. 15.666e (numéro du fragment
  ajouté ; les vers cités suivent le jalon 666e).
- **Ar. *Vesp.* 106–108** (référence) → 107–108.
- **Pl. *R.* 8.564d** (référence) → 8.564d–e.
- **Plu. *Praec. ger. reip.* 32** (référence) → 32, 823f ; **Plu. *De garr.* 4 (503d–504c)** → 4, 503f–504a
  (étendue du chapitre remplacée par celle de la citation).
- **Eust. 1718.9–11** (référence) → 1718 (ad *Od.* 12.204 ; Stallbaum II p. 19.28–30) : la ligne de Rome où
  commence la citation n'est pas déterminable sûrement d'après les astérisques de Stallbaum ; (citation)
  βομβυλιός → βομβυλίος, comme imprime Stallbaum.

### v. 46 (3 articles ; 33 parallèles)

Tout retrouvé. Contrôles sur l'image : Mœris p. 192, l. 37 Bekker ; CPG II p. 197 (Macar. 6.69) ; PCG II p. 288
(Anaxilas). Eur. *Ba.* 561–564 (ἔν-/θα coupé entre deux vers dans le TEI) et Verg. *Aen.* 8.26–27 (TEI latin)
conformes. Corrections :

- **Pi. *P.* 1.6–9** (référence) → 1.6–7.
- **Anaxil. ap. Ath. 13.558a** (référence) → Anaxil. fr. 22.5 K.-A. ap. Ath. 13.558a (numéro du fragment ajouté).

### vv. 47–48 (5 articles ; 42 parallèles + 1 témoin fusionné)

Tout retrouvé. Contrôles sur l'image : Stallbaum, *Iliade* II p. 315 et *Odyssée* II p. 19 (Eustathe) ;
Dübner p. 264 (Σ 48). Theodoridis III p. 242 (Phot. π 982, couche texte native) ; Catull. 63.72 (TEI latin).
Corrections :

- **Eur. *Alc.* 578–586** (référence) → 578–579 (la citation s'arrête à λύγκες).
- **Eust. 790.13** (référence) → 790 (ad *Il.* 10.67 ; Stallbaum II p. 315.32–33) ; **Eust. 1718.10–11** → 1718
  (ad *Od.* 12.204 ; Stallbaum II p. 19.30) : mêmes raisons qu'au v. 45.

### v. 49 (3 articles ; 35 parallèles + 3 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : CPG I p. 2 (Zen. 1.2) ; Érasme, LB II 543 E (*Adag.* 2.4.63). Suid. α 125
(mot coupé, α ὔλησις, dans le TEI) conforme. Pertinence faible mais défendable (contraste) pour App. Prov. 3.43
(Καπνίας ποιητής) ; gardé. Corrections :

- **Érasme, *Adag.* 2.4.63** (citation) : Ἀγαθώνειος → Ἀγαθώνιος, que porte LB (ligature -ος).
- **Pl. *Smp.* 201c** (référence) → 201b–c ; **Pi. *N.* 7.20–21** → 7.21.

### vv. 50–51 (6 articles ; 59 parallèles + 3 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Bergk, PLG⁴ II p. 392 (Archil. fr. 32) ; Kock III p. 400 (adesp. 12–14) ;
CPG II p. 197 (Macar. 6.74) ; Coulon, CUF I, apparat de *Nub.* 562. Theodoridis III p. 118 et 258 (Phot. ο 609,
π 1138, couche texte native) ; Ter. *An.* 267 et Plaut. *Amph.* 331 (TEI latins). Corrections :

- **Ar. *Nub.* 562** (pertinence) : le parallèle ne vaut pour προτέρους (conjecture du v. 50) que par la variante de
  V ; ajoutée d'après l'apparat de Coulon : (ἑτέρας RΦ : προτέρας V, Coulon). Le même apparat donne au v. 553
  πρότερον R pour πρώτιστον VΦ, autre exemple de la confusion (non ajouté : à l'auteur de juger).
- **Archil. fr. 32 Bergk ap. Ath. 10.447a–d** (référence) → Ath. 10.447b.
- **Ar. *Eq.* 877–879** (référence) → 877 ; **Eur. *Cyc.* 672–675** → 672.
- Pertinence faible (P1, gardés) : Lib. *Decl.* 26.34 et Zen. 6.5 (le chaudron de Dodone, bavardage) sous νήνεμος
  αἰθήρ.

### v. 52 (6 articles, dont 52–57 ; 72 parallèles + 8 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Adler II p. 143 (Suid. δ 1547), III p. 240 (λ 181) et IV p. 805 (χ 297) ;
Tittmann col. 569 (Zonaras) ; Dübner p. 5 (Σ *Ach.* 79) et p. 264 (Σ 52) ; Bethe II p. 84 (Poll. 7.117) et
Nauck² p. 167 (Soph. fr. 162) ; Kock I p. 217 et PCG VII p. 683–684 (Téléclide) ; Dindorf, *Schol. Eur.* I p. 2
(Vita Euripidis) ; Stallbaum, *Odyssée* II p. 221 (Eustathe) ; EM p. 288 (Sylburg, réimpr. 1816) ; Tosi n° 59 ;
Érasme, LB II 85 (*Adag.* 1.2.39). Σ *Od.* 19.574 (Dindorf II p. 686, TEI) conforme. Corrections :

- **Suid. δ 1547** (citation) : ἁψίδας → ἀψίδας (Adler ; coquille du TEI).
- **Telecl. fr. 39–40 Kock ap. Vit. Eur.** (référence) → Telecl. fr. 41 K.-A. (39 Kock) ap. Vit. Eur. p. 2 Dindorf :
  le fr. 40 Kock (= 42 K.-A.) est Εὐριπίδας σωκρατογόμφους, non cité ; (citation) Εὑριπίδῃ → Εὐριπίδῃ (coquille
  du TEI).
- **Eust. 1879** (référence) → 1878 (ad *Od.* 19.574 ; Stallbaum II p. 221.2–3) : le passage précède le début de
  la page 1879 de Rome.
- **Ar. *Eq.* 461–470** (référence) → 461–469, et « … » au lieu de « — » entre 463 et 468 (vv. 464–467 omis).
- **Ar. *Ran.* 799–801** → 799–800 ; **Ar. *Eq.* 542–544** → 542–543 ; **Theoc. 7.45–48** → 7.45–47 ;
  **Pl. *Lg.* 7.803a–b** → 7.803a ; **Pl. *R.* 2.377a** → 2.377a–b ; **Plu. *De fort. Rom.* 9** → 9, 321e
  (références).
- **Pl. *Phlb.* 56b–c** (citation) : changements d'interlocuteur marqués (… — πῇ; — κατά τε…).

### vv. 53–54 (5 articles ; 74 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : PCG VII p. 180–182 (Pherecr. fr. 155) ; Bethe II p. 85 (Poll. 7.119) ;
Bergk, PLG⁴ II p. 189 (Thgn. 805–806) ; CPG II p. 223 (Macar. 8.58) ; Adler IV p. 573 (Suid. τ 789) ; Tosi n° 30 ;
Érasme, LB II 217 (*Adag.* 1.5.92), 645 (2.8.30), 688 (2.10.16) ; Dübner p. 264 (Σ 53, 54). Theodoridis III p. 485
(Phot. τ 391, 396) et Cunningham p. 700 (*Synag.* B α 2625) sur la couche texte native. Prop. 2.34.43 = 2.34b.19 du
TEI (numérotation continue juste). Corrections :

- **Pherecr. fr. 155 K.-A.** (références) : vers précisés, 155.14–15 (Phrynis) et 155.27–28 (« Philoxène »), avec
  les pages de Stephanus du *De musica* (1141f, 1142a).
- **Timoth. ap. Ath. 3.122c** (référence) → 3.122d ; (pertinence) citation complétée : … τὰ παλαιά· καινὰ γὰρ μάλα
  κρείσσω.
- **Pi. *O.* 9.48–49** (pertinence) : citation complétée par νεωτέρων (v. 49), mot qui fait le parallèle.
- **Ar. *Ran.* 818–821** → 819–821 ; **Eur. *Cyc.* 661** → 661–662 ; **Jul. *Or.* 3.112a** → 3.111d–112a ;
  **Pi. *N.* 7.77–79** → 7.77–78 ; **Plu. *De glor. Ath.* 350e** → 8, 350d–e (références).
- **Érasme, *Adag.* 2.10.16** (citation) : « rem absurdum » et « descalpi », comme LB (la citation portait absurdam,
  desculpi).

### vv. 55–56 (6 articles, dont 56–57 ; 78 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : PCG IV p. 288 (Cratin. fr. 342) ; PCG III.2 p. 192–193 (Ar. fr. 341), 258
(fr. 488), 314 (fr. 592), 367 (fr. 719) ; Kock I p. 101–102 ; Bethe II p. 96 et 247 (Pollux) ; Meineke, Stob. *Flor.*
p. 100 (Hippodamos) ; CPG II p. 74 (Greg. Cypr. L 2.44) et p. 229 (Prov. Aesop. 11) ; Tosi n° 1375 ; Érasme, LB II
754 C (*Adag.* 3.2.33) ; Tittmann col. 449 (Zonaras) ; EM p. 237, l. 49–50 ; de Borries, Phrynichos p. 59 ;
Theodoridis II p. 369 (Phot. κ 309) ; Hercher II p. 162–163 (Ael. *VH* 14.13 : οἷον, le TEI porte οἶον par erreur) ;
Dübner p. 264 (Σ 55, 56). Suid. α 2754 et Soph. *Ichn.* 305 conformes (mots coupés, crochets, dans le TEI).
Corrections :

- **Cratin. fr. 342 K.-A.** (citation) : γνωμιδιώκτης, texte de Kassel–Austin ; γνωμοδιώκτης (Kock) passé en
  micro-apparat.
- **Ar. fr. 599 Kock** (référence) → Ar. fr. 592.35 K.-A. (599 Kock) ap. Ath. 15.701b.
- **Phot. s.v. κάναβος (I, p. 319 Naber)** (référence) → Phot. κ 309 (Theodoridis), page de Naber non contrôlée.
- **Plu. *De superst.* 6, 167e** (référence) → 167d (la citation précède le jalon 167e).
- **Poll. 7.163–165** → 7.165 ; **Phryn. *PS* 59 de Borries** → *PS* p. 59.5–6 de Borries.
- **Agatho ap. Ath. 5.185a** → 5.185a–b ; **13.584a** → 13.584a–b ; **Castorion ap. Ath. 10.454f–455b** →
  10.455a ; **Alex. ap. Ath. 4.165b–e** → 4.165e ; **Eub. vel Arar. ap. Ath. 13.562d** → 13.562c ;
  **Ar. *Ran.* 876–877** → 877 ; **Aesch. *Ag.* 1153** → 1152–1153 ; **Pl. *Phdr.* 267c** → 267b–c ;
  **Pl. *Ti.* 74d** → 74c–d ; ***AP* 16.210** → 16.210.6–7 (références).

### v. 57 (2 articles ; 38 parallèles)

Tout retrouvé. Contrôles sur l'image : Stallbaum, *Iliade* IV p. 83 (Eustathe) ; PCG IV p. 64 (Cephisod. fr. 3) ;
PCG VII p. 184 (Pherecr. fr. 159) et p. 619–620 (Strato fr. 1) ; Dübner p. 264 (Σ 57) et p. 321 (Σ *Eccl.* 920).
Arist. *de An.* 410a4–6 (jalons de ligne du TEI) et Σ *Il.* 18.470 (Dindorf, lemme 470) conformes ; Cunningham
p. 513 (*Synag.* χ 88). Corrections :

- **Eust. 1153.40–41** (référence) → 1153 (ad *Il.* 18.470 ; Stallbaum IV p. 83.38) : ligne de Rome incertaine.
- **Strato ap. Ath. 9.382b–383b** → Strato fr. 1.36–37 K.-A. ap. Ath. 9.383a.
- **Cephisod. ap. Ath. 15.689e–690a** → Cephisod. fr. 3.4–5 K.-A. ap. Ath. 15.689f, avec le texte de Kassel–Austin
  (βάκχαριν ; λαικάσομ᾽ ἄρα. βάκχαριν;).
- **Pherecr. fr. 149 Kock** → fr. 159 K.-A. (149 Kock), micro-apparat de la scholie ajouté (τοι … τὸ δῶρον Σ).
- **Ar. *Ach.* 537** → 536–537.

### v. 58 (5 articles, dont 58–60 ; 65 parallèles + 4 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Voigt p. 76 (Sapph. fr. 57) ; CPG I p. 4 (Zen. 1.15) ; CPG II p. 245
(Apostol. 1.24a) et p. 654 (15.95b) ; Tosi n° 2272 ; Érasme, LB II 485 E (*Adag.* 2.3.5) ; Adler II p. 729–730
(Suid. θ 497) ; Stallbaum, *Odyssée* I p. 262 (Eust. 1570.12) ; Bethe II p. 85 (Poll. 7.120) ; Theodoridis II p. 306
(Phot. θ 227) ; EM p. 455 ; Dübner p. 264 (Σ 58). Eur. *Or.* 1268–1270 : numérotation de Murray (le v. 1269 manque
par colométrie ; ἀγρότας ἀνήρ = 1270, comme le lemme de Σ *Or.* 1270) : référence juste. Σ *Or.* 1270 (Schwartz)
et Arist. *Ph.* 246a17–20 (jalons de Bekker du TEI) conformes. Corrections :

- **Zen. 1.15** (citation) : « : » après le lemme (CPG I p. 4), non « ; » (TEI) ; même correction pour **Zen. 2.80**
  (v. 45, CPG I p. 53) et **Zen. 2.90** (v. 63, CPG I p. 55).
- **Sapph. fr. 57** (référence) → fr. 57.1, 3 V. (vers et édition précisés).
- **Phot. s.v. θριγκός (I, p. 283 Naber)** (référence) → Phot. θ 227 (Theodoridis).
- **EM 455.52–57** (référence) → 455.53–55 ; ***Od.* 7.86–87** → 7.87.

### vv. 59–62 (9 articles, dont 59–62 ; 103 parallèles + 3 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Kock III p. 291 et PCG II p. 511–512 (Apollodore fr. 13) ; PCG VII
p. 156–159 (Pherecr. fr. 113) ; Dübner p. 259 (Σ *Lys.* 973–974) et p. 264 (Σ 60, 61, 62) ; Adler II p. 723
(Suid. θ 429) ; Theodoridis II p. 312 (Phot. θ 295) ; Dindorf, Pollux I p. 287 (5.168) ; Bethe II p. 234 (10.147) ;
Bekker, Mœris p. 212.27 et 213.11 (numéros de Hansen χ 1, χ 21 contrôlés dans les testimonia de
Hansen–Cunningham à Hsch. χ 575–576) ; Nauck² p. 138 (Soph. fr. 32 N. ; 35 R. d'après Latte, Hsch. λ 965) ; EM
p. 813. Theodoridis III p. 404 (Phot. σ 628) sur la couche texte. Archiloque : texte lu dans l'édition du papyrus
(DCLP). Corrections :

- **Archil. fr. 196a.21 West (= S 478.21)** (référence) : l'équivalence SLG, incontrôlable, remplacée par la
  référence du papyrus (P.Köln II 58, l. 14) ; le numéro de West est confirmé par Sommerstein 1994 et
  Austin–Olson 2004.
- **Apollod. com. fr. 13 Kock** (référence et citation) → fr. 13.7–9 K.-A. (13 Kock), « / » au lieu de « — »
  (un seul locuteur).
- **Pherecr. fr. 108.30–31 Kock (Ath. 6.268e)** → fr. 113.30–31 K.-A. (108 Kock) ap. Ath. 6.269b–c.
- **Phot. s.v. θωμοί (Naber)** → Phot. θ 295 (Theodoridis).
- **Poll. 5.168** (citation) : συσπείρασθαι (Dindorf), non συσπειράσασθαι ; **EM 813.13** (citation) : ἐείκοσι,
  non εἴκοσι.
- ***Il.* 5.499–501** → 5.499–500 ; ***AP* 9.301** → 9.301.1–2 ; **X. *Oec.* 18.3–4** → 18.3 (références).

### v. 63 (4 articles ; 68 parallèles + 5 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : Nauck² p. 301 (Soph. fr. 718) ; Érasme, LB II 195 (*Adag.* 1.5.36) ; Tosi
n° 1081 et 1096 ; CPG I p. 55 (Zen. 2.90, voir v. 58). Pl. *Euthd.* 273a (crochets de Burnet), Men. *Sent.* 146 J.
(Mon. 90 Meineke) et Arist. *EN* 1148b29–30 (jalons de Bekker) conformes. Corrections :

- **Pl. *Euthd.* 273a** → 273a–b ; **Arist. *Rh.* 2.12.15, 2.13.14** → pages de Bekker ajoutées (1389b, 1390a) ;
  **Ar. *Ach.* 396–397** → 397 ; **Soph. *Aj.* 1228–1230** → 1229–1230 (références).
- **Zen. 2.90** (citation) : « : » (voir v. 58).

### v. 64 (4 articles ; 68 parallèles + 12 témoins fusionnés, dont 4 sans entrée de collecte)

Tout retrouvé, y compris les témoins fusionnés sans entrée de collecte (*Synag.* χ 3, χ 4 ; EM 808.2, 808.4).
Contrôles sur l'image : Adler IV p. 793–794 (Suid. χ 161, 167, 168, et leurs testimonia : EM 808,2 ; 808,2–3 ;
808,4) ; EM p. 808 ; Kock I p. 723 et PCG VII (Strattis) ; Cunningham p. 508 (*Synag.* χ 1–4) et Theodoridis III
(Phot. π 1024) sur la couche texte. Eur. fr. 23 et 1025 N. (TEI de l'édition Nauck) conformes. Corrections :

- **EM 808.3** (témoin fusionné de Hsch. χ 20) → 808.2–3 (Adler, testimonia de χ 156).
- **Ar. *Plut.* 1187** (référence et citation) → 1186–1187, omission marquée (… au lieu d'une parenthèse).
- **Stratt. fr. 41.2 Kock** → fr. 41 Kock (= 42 K.-A. ; Σ *Vesp.* 1346a) : les deux vers sont cités ; Kassel–Austin
  renvoient eux-mêmes à *Thesm.* 64.
- **Pl. *Cri.* 45a** → 44e–45a ; **Pl. *Prt.* 347b** → 347b–c (références).

### vv. 65–66 (5 articles ; 73 parallèles + 14 témoins fusionnés)

Tout retrouvé. Contrôles sur l'image : CPG I p. 293 (Diogen. 7.42) ; Adler IV p. 794 (Suid. χ 168) ; Tosi n° 1286
et 2023 ; Érasme, LB II 161 D (*Adag.* 1.4.30) et 576 E – 577 A (2.5.87) ; Bekker, *Anecd.* I p. 78, l. 29–30
(Antiatticiste) ; PCG III.2 p. 160 (Ar. fr. 279) ; Dübner p. 90 (Σ *Nub.* 195) ; Coulon, CUF I (*Nub.* 219–221).
Quint. *Inst.* 11.1.27 (TEI latin) conforme. Corrections :

- **Ar. *Nub.* 218–220a** (référence) → 219–221 : « 220a » est la numérotation du TEI ; le vers est le 221 de la
  numérotation usuelle (Coulon).
- **Ar. *Ach.* 395–409** → 402–408 ; **Pl. *Prt.* 314d** → 314c–d (références).
- **Ar. fr. 268 Kock** → fr. 279 K.-A. (268 Kock).
- **Suid. χ 168** (citation) : βούλησθ᾽, non βούληθ᾽.
- **Σ *Nub.* 195** (citation) : crochets de Dübner reproduits autour de la phrase sur Pythagore.
