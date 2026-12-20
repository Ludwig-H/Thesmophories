# Fonds Alphonse Willems et Jean Taillardat (`.sources/`) — inventaire, transcriptions et contrôle qualité

> **État** (20 décembre 2026) : collecte exhaustive (Drive local + Google Drive + Internet Archive + Persée), transcription/OCR 8 cœurs (`fra+grc`), contrôle visuel (« à l'œil ») par famille de scans, **relecture visuelle intégrale (dont 2e passe adversariale) de l'ensemble des textes relatifs aux *Thesmophories*** (**8 éditions vérifiées, 357 pages/sections, 48 435 caractères grecs polytoniques**), et indexation plein texte FTS5 (`outils/corpus/willems_taillardat.py`).
>
> **Règle de dépôt.** Tous les PDF, scans, transcriptions brutes et transcriptions vérifiées ainsi que la base SQLite sont conservés exclusivement dans `.sources/` (ignoré par git). Ce document ne contient qu'un inventaire bibliographique, des repères de pages/vers et un bilan de fiabilité OCR.

---

## 1. Synthèse chiffrée et moteur de recherche local

| Auteur | Œuvres / articles OCR | Pages OCR | Caractères OCR (dont grec) | Éditions vérifiées « à l'œil » (*Thesmophories*) |
|---|---:|---:|---:|---|
| **Alphonse Willems** (1839–1912) | 26 | 2 910 | 4 163 391 (195 322 gr.) | **3 éditions vérifiées (219 p. / 15 445 gr.)** : Traduction annotée pp. 457–533 (77 p.), *Notes* pp. 535–584 (50 p., 2e passe + collation 1908), *Varia* Tomes I–III (92 p.) |
| **Jean Taillardat** (1920–2000) | 42 | 1 159 | 2 924 459 (440 242 gr.) | **5 éditions vérifiées (138 p. / 32 990 gr.)** : *Images* 1965 dossier *Thesm.* (122 p., 114 vers), *Thesm.* 1972 / 1986 / 1988 (10 p., 2e passe), *Varia* (*Suétone*, *REA* 1956, *REG* 1986, *BCH* 1982 : 6 sect.) |
| **Total** | **68 (+ 8 vérifiées)** | **4 069** | **7 087 850 (635 564 gr.)** | **8 éditions vérifiées : 357 sections/pages, 475 533 car., 48 435 car. grecs** |

### Interrogation plein texte (FTS5 français + grec polytonique)

Base locale : `.sources/web/willems_taillardat.sqlite` (reconstructible en quelques secondes).

```sh
python3 outils/corpus/willems_taillardat.py --indexer            # reconstruit l'index FTS5
python3 outils/corpus/willems_taillardat.py --stats              # statistiques par auteur et statut
python3 outils/corpus/willems_taillardat.py 'χοάνη'              # recherche grecque (insensible aux diacritiques)
python3 outils/corpus/willems_taillardat.py '"τῆς χώρας οὕνεκα"' # expression exacte
python3 outils/corpus/willems_taillardat.py 'κυβείας' --souple   # pliage OCR Didot (κ=χ, β=δ)
python3 outils/corpus/willems_taillardat.py '289' -a willems --verifie
```

Les versions océrisées des grands volumes du Drive ont également été déposées dans `.sources/drive/fichiers/Grec/Aristophane/OCR local/` et déclarées dans `outils/corpus/sources_drive.py` (en remplacement des anciens fichiers `ROC hellenike` où le français était transcrit en caractères grecs, des volumes sans couche grecque et des pages unitaires HathiTrust dupliquées).

---

## 2. Fonds Alphonse Willems

La bibliographie complète d'Alphonse Willems (64 numéros, établie par Maurice Leroy dans l'*Annuaire de l'Académie royale de Belgique*, 1968, pp. 24–36) confirme que **tous ses 27 mémoires sur Aristophane** (1894–1913) ont été recueillis, revus d'après ses exemplaires annotés et publiés dans l'édition posthume en trois volumes de 1919 (Ch. Lacomblé et L. Leclère, Paris Hachette / Bruxelles Lebègue).

### 2.1 Édition posthume définitive (1919, Drive → OCR local `fra+grc`)

- **Tome I** (*Acharniens*, *Cavaliers*, *Nuées*, *Guêpes* ; Préface de L. Parmentier, Notes biographiques de Ch. Lacomblé ; 654 p. PDF).
  - Source : `.sources/drive/fichiers/Grec/Aristophane/Willems/Aristophanes Aristophane  v 1.pdf`
  - Transcription : `.sources/web/willems/transcriptions/Willems_1919_Tome1_Acharniens_Cavaliers_Nuees_Guepes.txt`
  - PDF cherchable : `.sources/drive/fichiers/Grec/Aristophane/OCR local/Willems 1919, Aristophane Tome I (OCR).pdf`
- **Tome II** (*La Paix*, *Les Oiseaux*, *Lysistrata*, ***Les Thesmophories*** ; 604 p. PDF ; **400 DPI** sur les *Thesmophories*).
  - Source : `.sources/drive/fichiers/Grec/Aristophane/Willems/Aristophanes Aristophane  v 2.pdf`
  - Transcription complète : `.sources/web/willems/transcriptions/Willems_1919_Tome2_Paix_Oiseaux_Lysistrata_Thesmophories.txt`
  - Extrait *Thesmophories* (pp. 457–584 = PDF pp. 469–596 : traduction annotée pp. 457–533, *Notes* pp. 535–579, Index pp. 581–582, Errata pp. 583–584) : `.sources/web/willems/transcriptions/Willems_1919_Tome2_Les_Thesmophories_Traduction_Notes_Index.txt`
  - **Éditions vérifiées « à l'œil » (100 % des *Thesmophories* chez Willems)** :
    - *Traduction annotée des Thesmophories* (pp. 457–533, **77/77 p. relues page par page** avec zooms 3×–4× sur les 56 pages à notes grecques, dont p. 467 n. 1 `ἀλλ’ ἦ`, p. 495 n. 1 `κάρδαμον`, erratum p. 528 l. 7) : `.sources/web/willems/transcriptions_verifiees/Willems_1919_Tome2_Traduction_Thesmophories_verifie.md`
    - *Notes sur les Thesmophories*, Index des 29 passages et Errata du Tome II (pp. 535–584, **50/50 p. relues en 2 passes dont contre-expertise adversariale au zoom jusqu'à 12×** + collation complète avec le mémoire original de 1908) : `.sources/web/willems/transcriptions_verifiees/Willems_1919_Tome2_Notes_Thesmophories_verifie.md` (rapport de collation 1908 → 1919 : `.sources/web/willems/Willems_1908_vs_1919_variantes_Thesmophories.md`)
    - *Varia Thesmophories* (tous les renvois aux *Thesmophories* dans les Tomes I [36 p.], II hors *Thesm.* [32 p.] et III [24 p., dont *Le Nu dans la Comédie*, *Les Athéniennes au théâtre*, *Les Athéniens à l'Ecclésie*, *Aristophane et la démocratie athénienne*], **92/92 p. relues à l'œil** avec redressement des numéros de vers corrompus par l'OCR) : `.sources/web/willems/transcriptions_verifiees/Willems_1919_Varia_Thesmophories_verifie.md`
  - PDF cherchable : `.sources/drive/fichiers/Grec/Aristophane/OCR local/Willems 1919, Aristophane Tome II (OCR).pdf`
- **Tome III** (*Les Grenouilles*, *L'Ecclésie des femmes*, *Ploutos*, *Notes diverses et Études détachées* I–VIII : *Une traduction nouvelle*, *Le Nu dans la Comédie*, *Du choix des mots*, *La monodie crétique*, *Les régates*, *Les Athéniennes au théâtre*, *Les Athéniens à l'Ecclésie*, *Aristophane et la démocratie athénienne* ; 498 p. PDF).
  - Source : `.sources/drive/fichiers/Grec/Aristophane/Willems/Aristophanes Aristophane  v 3.pdf`
  - Transcription : `.sources/web/willems/transcriptions/Willems_1919_Tome3_Grenouilles_Ecclesie_Ploutos_Etudes.txt`
  - PDF cherchable : `.sources/drive/fichiers/Grec/Aristophane/OCR local/Willems 1919, Aristophane Tome III (OCR).pdf`

### 2.2 Éditions originales, recueils et tirés à part (Web : Internet Archive, Persée ; Drive)

| Année | Titre et support original | Provenance | Localisation (`.sources/`) | Pages |
|---|---|---|---|---:|
| 1870 | *Le Dictionnaire de Littré* (*L'Indépendance belge*) | Drive (ULB) | `drive/.../Willems/VX-013746...pdf` → `web/willems/transcriptions/` | 24 |
| 1874 | *L'Homme au masque de fer* (*L'Indépendance belge*) | Drive (ULB) | `drive/.../Willems/VX-013747...pdf` → `web/willems/transcriptions/` | 22 |
| 1879 | *La première édition des Maximes de La Rochefoucauld (Elzevier 1664)* | Drive (ULB) | `drive/.../Willems/VX-013748...pdf` → `web/willems/transcriptions/` | 14 |
| 1883 | *Notes et corrections sur l'Hippolyte d'Euripide* (tiré à part Bruxelles) | Internet Archive (`notesetcorrecti00willgoog`) | `web/willems/pdfs/Willems_1883_Notes_Hippolyte_Euripide.pdf` | 92 |
| 1884 | *Notes et corrections sur l'Hippolyte d'Euripide* (*MARB* t. 36) | Persée (`marb_0770-8459_1884_num_36_3_2516`, 1500 px) | `web/willems/persee/Willems_1884_MARB36_Notes_Hippolyte_Euripide.pdf` | 86 |
| 1897–1907 | *Notes sur Aristophane* (recueil factice des extraits *Bull. Acad. Roy. Belg.*) | Internet Archive (`notessuraristoph00will`) & Drive | `web/editions/1897_Bruxelles_Willems_Notes/` + `OCR local/` | 468 |
| 1899 | *Notes sur la Paix d'Aristophane* (*Bull. Acad. Roy. Belg.*) | Internet Archive (`notessurlapaixda00will`) | `web/willems/pdfs/Willems_1899_Notes_Paix.pdf` | 56 |
| 1901 | *Notes supplémentaires sur les Guêpes et sur les Cavaliers* (*Bull.*) | Internet Archive (`notessupplementa00will`) | `web/willems/pdfs/Willems_1901_Notes_supp_Guepes_Cavaliers.pdf` | 60 |
| 1901 | *Le Nu dans la comédie ancienne des Grecs* (*Bull.*, non rogné) | Extrait non rogné du recueil 1897–1907 (pp. 123–149 ; remplace IA rogné) | `web/willems/pdfs/Willems_1901_Nu_dans_la_comedie.pdf` | 27 |
| 1903 | *Du choix des mots chez les Attiques (Cavaliers)* (*RIPB* 46, pp. 1–7) | Internet Archive (`RevueDeLInstructionPubliqueEnBelgique1903`) | `web/willems/pdfs/Willems_1903_RIPB46_Choix_des_mots_Attiques.pdf` | 7 |
| 1904 | *Notes sur la Lysistrata d'Aristophane* (*Bull.*) | Internet Archive (`notessurlalysist00will`) | `web/willems/pdfs/Willems_1904_Notes_Lysistrata.pdf` | 60 |
| 1904 | *Les régates à Athènes* (*RIPB* 47, pp. 81–87) | Internet Archive (`RevueDeLInstructionPubliqueEnBelgique1904`) | `web/willems/pdfs/Willems_1904_RIPB47_Regates_Athenes.pdf` | 7 |
| 1904 | *Qu'est-ce que la monodie crétique ?* (*Mélanges P. Frédéricq*, pp. 3–8) | Internet Archive (`mlangespaulfrdr00hoffgoog`) | `web/willems/pdfs/Willems_1904_Melanges_Fredericq_Monodie_cretique.pdf` | 6 |
| 1905 | *Les Athéniennes au théâtre* (*RIPB* 48, pp. 245–252) | Internet Archive (`lesathniennesa00willuoft`) | `web/willems/pdfs/Willems_1905_Atheniennes_au_theatre.pdf` | 16 |
| 1905 | *Les Athéniens à l'Ecclésie* (*Bull.*) | Drive (ULB) | `drive/.../Willems/VX-013757...pdf` | 12 |
| 1906 | *Aristophane, Cavaliers, 537–540* (*REG* 19, pp. 383–388) | Persée (`reg_0035-2039_1906_num_19_86_6377`, 1500 px) | `web/willems/persee/Willems_1906_REG19_Cavaliers_537_540.pdf` | 6 |
| 1907 | *Aristophane et la démocratie athénienne* (*Bull.*) | Drive (ULB) | `drive/.../Willems/VX-013759...pdf` | 38 |
| 1908 | ***Notes sur les Thesmophories et le Ploutos d'Aristophane*** (*Bull.* n° 11, pp. 625–693, 400 DPI) | Web (`etudes/willems1908/`) | `web/etudes/willems1908/Willems_1908_Notes_Thesm_Ploutos_BullAcadBelg.pdf` + `OCR local/` | 71 |
| 1912 | *La recension des « Guêpes » par M. de Wilamowitz-Moellendorff* (*Bull.*) | Drive (ULB) | `drive/.../Willems/VX-013762...pdf` | 24 |
| 1912–1968 | Biographies et nécrologies (Funérailles 1912, *RA* 1913, Cambier 1967, M. Leroy 1968 avec bibliographie complète `[1]`–`[64]`) | Drive (ULB) | `drive/.../Willems/{Biographie,nécro,VX-013763,VAR-587115}.pdf` | 51 |

### 2.3 Repère des passages des *Thesmophories* commentés par Willems (1919, t. II, pp. 535–582)

- **Avant-propos** (pp. 535–537) : défense méthodologique de la tradition du *Ravennas* (vv. 59, 79, 198, 306, 452, 475, 495, 514, 570, 771, 774, etc.).
- **28 notes critiques** (pp. 538–579) et **29 entrées d'Index** (pp. 581–582) :
  - **vv. 18** (`χοάνην`, n° 1, p. 538), **21** (`οἷόν γέ που`, n° 2, p. 540), **23** (interpolé, n° 3, p. 541), **217** (`διδόναι`, n° 4, p. 542), **230** (`ἔχ᾽ ἀτρέμα`, n° 5, p. 543), **263** (`χαλαρά`, n° 6, p. 543), **281** (`ἀνέρχεθ᾽ ὑπὸ`, n° 7, p. 544), **289** (`χοῖρον ἀνδρός`, n° 8, p. 547), **354** (`τέλεα γενέσθαι`, n° 9, p. 550), **365** (`ἐπάγουσι`, n° 10, p. 551), **400** (`(ξυμ)πλέκῃ`, n° 11, p. 553), **419** (`προαιρούσαις`, n° 12, p. 554), **500** (interpolé, n° 13, p. 555), **510** (`τέξω`, n° 14, p. 556), **532** (`πλὴν εἰ γυναῖκες`, n° 15, p. 557), **569** (`πρόσθες`, n° 16, p. 558), **575** (`ὅτι μὲν φίλος`, n° 17, p. 558), **593** (`ἠνείχετο`, n° 18, p. 559), **616** (`κάρδαμα`, Trad. p. 495 n. 1), **633** (n° 19, p. 560), **655–685** (chœur, n° 19/20, pp. 560–562), **656** (`ἀποδύσας`, n° 20, p. 562), **710** (`ἥκεις`, n° 21, p. 563), **773** (`τἀγάλματ᾽`, n° 22, p. 564), **809** (`παραδούς`, n° 23, p. 567), **811** (`ἐς πόλιν ἔλθοι`, n° 24, p. 569), **1019** (`κλύεις`, n° 25, p. 571), **1050** (`ἀστήρ`, n° 26, p. 572), **1054** (`λαιμότμητ᾽`, n° 27, p. 577), **1181** (`ἄνωθεν`, n° 28, p. 578).
- **Errata des *Thesmophories*** (t. II, p. 584) : p. 528 l. 7 ; Notes p. 556 l. 4 (`γὰρ`), l. 11 (`ἰκετεύω` [*sic*, pour `ἱκετεύω`]) ; p. 561 l. 14 (`νέων`).

---

## 3. Fonds Jean Taillardat

### 3.1 Ouvrages majeurs (Drive → OCR local `fra+grc` refait à neuf)

- ***Les images d'Aristophane. Études de langue et de style*** (2e tirage revu et corrigé, Paris, Les Belles Lettres, 1965 ; 278 doubles pages scannées → **découpées automatiquement en 556 pages simples** à la pliure centrale, 300 DPI `fra+grc`).
  - Source : `.sources/drive/Taillardat/Taillardat_1965_Les_images_d_Aristophane.pdf`
  - Transcription propre (556 p.) : `.sources/web/taillardat/transcriptions/Taillardat_1965_Les_images_d_Aristophane.txt`
  - PDF cherchable (556 pages simples) : `.sources/drive/fichiers/Grec/Aristophane/OCR local/Taillardat, Les images d'Aristophane (OCR).pdf`
  - **Couverture *Thesmophories* (100 % vérifiée à l'œil)** : **122 pages uniques** (110 pages primaires, incluant 4 pages récupérées sous `T'hesm.` + *Index* p. 520, complétées par les pages adjacentes de débordement et **reclassées dans l'ordre exact de la pagination imprimée pp. 6–520**, corrigeant une inversion de cahiers dans le PDF Drive), **114 vers distincts** (dont vv. 761 [§ 291, marge gauche restaurée à l'œil] et 782 [§ 524] à l'*Index des passages spécialement étudiés*, p. 520) : `.sources/web/taillardat/transcriptions_verifiees/Taillardat_1965_Images_Thesmophories_verifie.md` (et dossier consolidé 100 % vérifié dans `.sources/web/taillardat/dossier_thesmophories_taillardat.md`).
- **Passages *Varia* de Taillardat sur les *Thesmophories* (100 % vérifiés à l'œil)** : `.sources/web/taillardat/transcriptions_verifiees/Taillardat_Varia_Thesmophories_verifie.md` — réunit *Suétone* 1967 pp. 127–128 (notice ⁶³`Εἰδομαλίδης`, *Thesm.* 191), *REA* 58 (1956) pp. 190–191 (*Thesm.* 491 sq.), *REG* 99 (1986) p. 226 (*Thesm.* 436), et *BCH* 106 (1982) p. 18 n. 39 (Garlan–Masson, discuté par Taillardat en *BCH* 107, 1983 : récupération sur scan du renvoi `*Thesm.*, v. 160` sur `ἀγρεῖος`, auparavant brouillé par l'OCR 2 colonnes).
- ***Suétone. Περὶ βλασφημιῶν. Περὶ παιδιῶν (Extraits byzantins)*** (Paris, Les Belles Lettres, 1967 ; 192 p. ; remplace l'ancien OCR gImagereader où le grec était illisible).
  - Source : `.sources/drive/Taillardat/Taillardat_1967_Suetone_Peri_paidion.pdf`
  - Transcription propre : `.sources/web/taillardat/transcriptions/Taillardat_1967_Suetone_Peri_blasphemion_Peri_paidion.txt`
  - PDF cherchable : `.sources/drive/fichiers/Grec/Aristophane/OCR local/Taillardat 1967, Suetone Peri blasphemion Peri paidion (OCR).pdf`

### 3.2 Études hors Persée (Drive → OCR 400 DPI + vérification visuelle)

- **A. Blanc, J. Taillardat**, « Aristophane, *Thesmophories*, v. 366 : τῆς χώρας οὕνεκα et l'ambition des oligarques dans l'hiver de 412-411 », *Revue de philologie* 60 (1986), pp. 183–186.
  - Scan image seul du Drive → **transcription 100 % vérifiée à l'œil** : `.sources/web/taillardat/transcriptions_verifiees/Blanc_Taillardat_1986_RPh60_Thesmophories_v366_verifie.md` (+ PDF cherchable dans `OCR local/`).
- **J. Taillardat**, « Une ambiguïté voulue : *Pompholugopaphlasmata* (Aristophane, *Ranae*, v. 249) », *Collectanea Philologica* 2 (1995), pp. 253–258.
  - Transcription 400 DPI : `.sources/web/taillardat/transcriptions/Taillardat_1995_CollectaneaPhilologica2_Ranae_249.txt` (+ PDF cherchable dans `OCR local/`).

### 3.3 Corpus complet Persée (38 documents, scans 1500 px assemblés en PDF + OCR `fra+grc`)

Tous stockés dans `.sources/web/taillardat/persee/` (PDF 1500 px + OCR natif Persée + métadonnées JSON) et transcrits en polytonique dans `.sources/web/taillardat/transcriptions/` :

1. **22 articles et recensions de la notice d'autorité Persée (`authority/279523`, 1948–2001)** :
   - Aristophane et comédie : *Sur le vers 819 des Grenouilles* (*REG* 61, 1948) ; *Comica* (*Nuées* 955, *Cav.* 326, 963, fr. 101, 694 Kock, Cratinus fr. 170, 214 ; *REG* 64, 1951) ; *Aristophanea* (*Bull. Budé*, 1961) ; *Images et matrices métaphoriques* (*Bull. Budé LH* 36, 1977) ; *Le Spartiate et la chienne de Sériphos (Ach. 541–542)* (*ISTA* 790, 2001).
   - Langue, lexique, mycénien, épigraphie, poésie : c.r. Saint-Denis (*REG* 61, 1948) ; c.r. Erbse *Attizistische Lexika* (*Bull. Budé*, 1952) ; *Le groupe familier grec : κινδάνω…* (*REA* 58, 1956) ; *Sur certains traits du vocabulaire grec* (*REG* 71, 1958) ; *Notules mycéniennes* (*REG* 73, 1960) ; *Optatif « éolien » et imparfait de désidératif* (*REA* 69, 1967) ; *Isocrate XV, 311* (*REG* 80, 1967) ; *Le thème ψαλ-, ψελ-* (*REG* 91, 1978) ; *Une vox nihili : φηρεατικῶς* (avec J. Jouanna, *REG* 93, 1980) ; *Allocution du président* (*REG* 93, 1980) ; *Φιλότης, πίστις et foedus* (*REG* 95, 1982) ; *Les acclamations pédérastiques de Kalami* (avec Y. Garlan et O. Masson, *BCH* 106, 1982) ; *Μυικκος Αγρεος ou Αγριος* (*BCH* 107, 1983) ; *Une Panégyrie en Crète mycénienne ?* (*REG* 97, 1984) ; *Deux passages de la VIIIe Pythique* (*REG* 99, 1986) ; *L'épitaphe burlesque de Cleitorios* (*MOM* 19, 1989) ; *Σάβωνις : un autre nom de Sabazios ?* (*REG* 110, 1997).
2. **12 communications dans les *Actes de l'Association des Études Grecques* (*REG*, 1949–1994)** (extraites isolément dans `.sources/web/taillardat/communications_reg/`) :
   - **1949** (*REG* 62) : *Aristophane, Nuées 955*
   - **1953** (*REG* 66) : *Mots comiques chez Suétone, Περὶ βλασφημιῶν*
   - **1956** (*REG* 69) : *Calembours sur des noms propres chez Aristophane (Guêpes 1414 ; Paix 864 ; Eccl. 1101)*
   - **1959** (*REG* 72) : *Le sens d'« amorgos » (Empédocle, fr. 84) et les lanternes dans l'antiquité*
   - **1972** (*REG* 85, pp. XXII–XXIII) : ***Aristophane, Thesmophories, v. 123–127*** → **transcription vérifiée à l'œil** (`transcriptions_verifiees/Taillardat_1972_REG85_Thesmophories_123_127_verifie.md`)
   - **1981** (*REG* 94) : *Φιλότης et πίστις*
   - **1982** (*REG* 95) : *Aristophane, Nuées, 1005 sqq. (ἀποτρέχειν) et une épigramme funéraire du musée d'Alexandrie*
   - **1984** (*REG* 97) : *Une panégyrie en Crète mycénienne (KN Fp 14) ?*
   - **1985** (*REG* 98) : *Pindare, Pythique VIII, 78 : μέτρῳ καταβαίνει et l'arbitrage*
   - **1987** (*REG* 100) : *Sens et étymologie de τριτογένεια*
   - **1988** (*REG* 101, pp. XVI–XIX) : ***Aristophane, Thesmophories v. 247, 289, 721 sqq. : essai d'interprétation du texte transmis*** → **transcription vérifiée à l'œil** (`transcriptions_verifiees/Taillardat_1988_REG101_Thesmophories_247_289_721_verifie.md`)
   - **1994** (*REG* 107) : *Théocrite, Idylle XV, v. 30* (note de lecture du 5 février 1972)
3. **Nécrologie et comptes rendus sur l'œuvre** :
   - Allocution de S. Follet (*REG* 114, 2001 : nécrologie de J. Taillardat, 6 oct. 1920 – 17 sept. 2000) ; c.r. de G. Roux sur *Les images d'Aristophane* (*REG* 79, 1966) ; c.r. de Ch. Mugler sur *Suétone* (*REA* 71, 1969) ; c.r. de D. Arnould sur *Logopédies* (*REG* 103, 1990).

### 3.4 Références repérées hors accès libre (pour mémoire)

Quelques articles tardifs ou chapitres sous barrière éditeur/anti-bot n'ont pas été téléchargés automatiquement : J. Taillardat, « Recherches sur les noms composés » (*RPh* 81.1, 2007/2009, Cairn) ; « Λακαταπύγων et mycénien *warapisiro* » (Brill, 1992) ; « *Aristophane, Ecclesiazousae* 148 » (*Minos* / *Philokypros*, 2000) ; « *Kybalhn* et la proscynèse » (*Epieikeia*, 2000) ; « *Notes sur le Dyscolos* » (*Chronique d'Égypte*, 1960) ; « *La trière athénienne* » (De Gruyter, 1968) ; *Logopédies : mélanges offerts à Jean Taillardat* (Peeters, 1988).

---

## 4. Contrôle visuel (« à l'œil ») de la qualité OCR par famille de scans

| Famille de scans | Qualité visuelle | Français | Grec polytonique | Observations et remédiations |
|---|---|---|---|---|
| **Willems 1919 *Les Thesmophories* (Traduction + Notes + Varia, 219 p.)** | 1-bit net | **100 %** | **100 %** | **Relu et corrigé à l'œil page par page** (2e passe adversariale au zoom jusqu'à 12× + collation 1908 sur les *Notes* pp. 535–584 ; 77 p. de traduction annotée + 92 p. de *Varia* Tomes I–III vérifiées ; 0 confusion Didot `κ`/`χ` ou `β`/`δ`, alignement diplomatique exact avec les *Errata* p. 584). |
| **Taillardat *Thesmophories* (3 études + *Images* 122 p. + *Varia*, 138 p.)** | 1500 px / 300–400 DPI | **100 %** | **100 %** | **Relus et corrigés à l'œil page par page** (2e passe adversariale au zoom 5× sur 1972/1986/1988 ; 122 p. d'*Images* 1965 reclassées dans l'ordre imprimé pp. 6–520, marge gauche de p. 149 § 291 restaurée, 114 vers vérifiés ; *Suétone* p. 127–128 et *BCH* 106 p. 18 n. 39 `*Thesm.* v. 160` rétablis). |
| **Taillardat 1965 (*Images*, 556 p. découpées)** | Gris net | ≈ 99 % | ≈ 97 % | Découpage central vérifié à l'œil (y compris doubles pages décalées à 43 %–47 %) ; 25 pages courtes = pages blanches/faux-titres. |
| **Willems 1919 (Tomes I–III, hors *Notes Thesm.*)** | 1-bit net | ≈ 99,5 % | ≈ 95–97 % | Confusion Didot récurrente `κ` gras → `χ` ; utiliser `--souple` pour la recherche et vérifier toute citation grecque sur l'image. |
| **Willems 1897–1907 & tirés à part IA/RIPB/Persée/ULB** | Couleur / 1500 px | ≈ 99 % | ≈ 95–98 % | **Scan IA rogné à droite repéré à l'œil** sur *Le Nu* (1901) et **remplacé** par l'exemplaire non rogné du recueil 1897–1907 (pp. 123–149). |
| **Willems 1908 (*Bull. Acad. Roy. Belg.*)** | Couleur un peu doux | ≈ 99 % | ≈ 93 % | Doublon antérieur de 1919 t. II ; privilégier l'édition vérifiée de 1919 pour le texte des notes. |
| **Taillardat Persée (38 docs, 1500 px)** | Très net | ≈ 99 % | ≈ 96–98 % | Les taux `wrd` élevés sur *Notules mycéniennes* (1960) et *κινδάνω* (1956) correspondent aux astérisques et symboles linguistiques (`*`, `<`, `=`). |
| **Taillardat 1967 (*Suétone*, 192 p.)** | Net (corps 7–9 pt) | ≈ 98 % | ≈ 92–95 % | Deux limites typographiques Belles Lettres : exposants numériques collés aux lemmes grecs (`¹⁵⁶βώμαξ`) et `β` cursif lu `δ`/`θ` (`κυβείας` → `κυδείας`) ; employer `--souple` et contrôler sur le scan. |
