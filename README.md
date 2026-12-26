# Aristophane, *Les Thesmophories* — édition sur le *Ravennas*

Nouvelle édition philologique des *Thesmophories* (Θεσμοφοριάζουσαι), fondée sur le
seul témoin médiéval de la pièce, le *Ravennas* (Ravenne, Biblioteca Classense,
ms. 429, milieu du Xᵉ siècle, ff. 162v–177r) : transcription diplomatique, apparat,
*loci paralleli*, commentaire critique, texte établi, traduction et commentaire.

> **État du chantier** (26 décembre 2026) : un **audit général est en cours** (transcription relue sur
> l'image, texte, références, lieux parallèles, lexiques et proverbes).
>
> - **Transcription diplomatique** : les 30 pages (1 283 lignes, 461 scholies et gloses, après suppression de 5 décalques en miroir sur `f170v` et `f174v`) et leurs `diplo.tex` sont faits ; 10 folios de la campagne de relecture aveugle sont entièrement contre-vérifiés et portés (`f170r`, `f170v`, `f171r`, `f171v`, `f172r`, `f174r`, `f174v`, `f175r`, `f176r`, `f177r`), plus corrections ponctuelles sur `f164v`, `f165r`, `f166r`, `f169r`, `f175v`, `f176v` (`f175v`, `f176v` restent à contre-vérifier).
>   Études : [mains et graphie](ravennas/ETUDE_GRAPHOLOGIQUE.md), [couches d'écriture](ravennas/STRATIGRAPHIE_COUCHES.md) (921 interventions synchronisées),
>   [119 cas philologiques](ravennas/CAS_PHILOLOGIQUES.md) (les 50 derniers restent à contrôler).
> - ***Loci paralleli*** : rédigés pour les 30 pages (`f162v`–`f177r`, vv. 1–1231), chaque lieu contrôlé sur sa source primaire.
> - **Apparat critique** : rédigé pour les 30 pages (`f162v`–`f177r`, vv. 1–1231) ; l'ensemble des 30 pages
>   est aligné sur le texte établi et contre-vérifié sur les sources primaires (R, Juntine 1516, Bâle 1532,
>   Zanetti 1538, Brubach 1544, papyrus, Souda) ; dossiers critiques dans `edition/donnees/dossiers/`.
> - **Texte, traduction, commentaires et liminaires** : en place pour les 30 pages ; constats de fait de l'audit
>   portés sur `f162v`–`f166r`, coquilles de références corrigées sur `f167v`–`f176v` et 313 avis critiques
>   (`190` en commentaire critique, `123` en commentaire de la pièce) intégrés sur les 30 folios (points ouverts
>   consignés dans [`edition/ARBITRAGES_OUVERTS.md`](edition/ARBITRAGES_OUVERTS.md)). Deux chapitres liminaires
>   (`edition/chapitres.tex`) et trois index contrôlés (`edition/index/` : 451 + 38 gloses d'Hésychius,
>   97 proverbes en 113 entrées, 149 images en 174 entrées) sont intégrés au volume ; l'introduction générale
>   et les annexes de 2023 (`latex/`) restent à reprendre.
>
> Le volume se compile (voir plus bas) ; le PDF sera déposé ici avec la première version.

## Conception : une unité de quatre pages (et plus) par folio du manuscrit

1. **Double page I** — à gauche, la transcription diplomatique de la page de R
   (disposition, sigles, corrections, abréviations expliquées ; une couleur par main ;
   fautes évidentes et d'accentuation corrigées), l'apparat critique dans le prolongement
   des lignes, puis les *loci paralleli* et le commentaire critique ; à droite, le
   fac-similé de la page, aussi grand que possible.
2. **Double page(s) II** — à gauche, le texte grec établi (structure, mètres,
   scansion des parties chantées) ; à droite, la traduction (didascalies) ; au bas des
   deux pages, le commentaire de la pièce.

Format 230 × 310 mm, marges réduites ; polices libres : EB Garamond (français),
GFS Porson (grec établi), Cardo (transcription du manuscrit).

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| [`edition/`](edition/) | l'édition : classe LuaLaTeX `thesmo.cls`, document maître `thesmophories.tex`, un dossier par folio (`folios/fXXX/` : `diplo.tex`, `apparat.tex`, `paralleles.tex`, `critique.tex`, `texte.tex`, `commentaire.tex`), données (`donnees/`), [conventions](edition/CONVENTIONS.md) |
| [`ravennas/`](ravennas/) | le manuscrit : [étude graphologique](ravennas/ETUDE_GRAPHOLOGIQUE.md), [stratigraphie des couches](ravennas/STRATIGRAPHIE_COUCHES.md), [cas philologiques](ravennas/CAS_PHILOLOGIQUES.md) (119 notices), [guide de transcription](ravennas/GUIDE_TRANSCRIPTION.md), segmentation des pages, transcription diplomatique vérifiée 30/30 (format XML : [spécification](ravennas/FORMAT_TRANSCRIPTION.md)) |
| [`recherche/`](recherche/) | recension : éditions et sources des conjectures, numérotation des vers, dossier sur le manuscrit, *Monacensis* gr. 492, scholies, papyri, testimonia, métrique, études, [travaux de 2004 à 2026](recherche/bibliographie_recente.md), corpus numériques |
| [`outils/`](outils/) | scripts : images (recadrage, segmentation, versions améliorées), corpus grec local et moteur de recherche, extraction des travaux antérieurs, transcription, rédaction des *loci paralleli* (`paralleles/`) |
| [`latex/`](latex/) | travaux de l'auteur, version de 2023 (texte, apparat, traduction, commentaire, introduction, annexes, index, figures), source de la présente édition |
| [`ravennas_1904_bnf/`](ravennas_1904_bnf/) | planches du fac-similé phototypique de 1904 (ff. 162v–163r), manifeste IIIF de la Classense |
| [`dossier_ravennas_thesmophories/`](dossier_ravennas_thesmophories/) | images haute définition des 30 pages (`folios_individuels_ff162v-177r/`) |

Les documents sous droits utilisés pour le travail (éditions et commentaires modernes,
etc.) ne sont pas versionnés, non plus que la reproduction intégrale du fac-similé de 1904
(exemplaire de la BnF), consultée pour la transcription.

## Compiler

```sh
outils/installer_environnement.sh     # une fois (TeX Live LuaTeX, outils Python)
edition/compiler.sh thesmophories.tex 2
edition/compiler_folio.sh f162v       # un folio seul, pour essai
```
