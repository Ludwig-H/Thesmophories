# Stratigraphie fine des couches de rédaction du *Ravennas* (*Thesmophories*, ff. 162v–177r)

*Synthèse établie le 20 décembre 2026 et mise à jour le 25 décembre 2026 après contre-vérification visuelle sur les 30 folios (`ravennas/transcription/f162v.xml`–`f177r.xml` : 1 283 lignes matérielles, 461 scholies, 921 interventions balisées), confrontée au fac-similé phototypique de Leyde (1904), au Monacensis gr. 492 (M, v. 1505), à l'édition Juntine (1516) et aux dix autres comédies du manuscrit (Classense Tomes 1–2 et Leyde 1904). Complète et actualise `ravennas/ETUDE_GRAPHOLOGIQUE.md` (1er nov. 2026).*

- **Jeu de données complet des 921 interventions** : [`graphologie/couches_30folios.tsv`](graphologie/couches_30folios.tsv) (régénéré et contrôlé par [`outils/graphologie/extraire_couches.py`](../outils/graphologie/extraire_couches.py))
- **Planches comparatives haute résolution** :
  - [`planche_01_rsch_vs_T_S1_S2.jpg`](graphologie/planches/planche_01_rsch_vs_T_S1_S2.jpg) — Minuscule marginale du f. 162v (`Rsch`) confrontée à T, S1 (= A d'Allen) et S2 (= B d'Allen)
  - [`planche_02_couche_R3.jpg`](graphologie/planches/planche_02_couche_R3.jpg) — Les 6 interventions confirmées de `R3` (encre brun-noir, ΔB/R ≤ −0,30) + témoin de contrôle `f169r` l. 21
  - [`planche_03_grammairien_accents.jpg`](graphologie/planches/planche_03_grammairien_accents.jpg) — Couche des corrections d'accents (`✓` grave→aigu, `\ /` séparés, graves barrés) en décorrélation Lab et carte B/R
  - [`planche_04_couche_1516_Rrec.jpg`](graphologie/planches/planche_04_couche_1516_Rrec.jpg) — Couche de la Juntine de 1516 (`Rrec`) : émendations textuelles, repassages, repères mine/encre, et contraste transversal *Lysistrata* vs *Ecclésiazouses*

---

## 1. Bilan quantitatif des 30 folios vérifiés

L'extraction systématique sur l'ensemble des 30 fichiers DiploXML validés (0 erreur de validation) recense **921 interventions** dans la colonne de texte et la bande des sigles (hors paragraphoi ordinaires de T) ainsi que **461 scholies et gloses marginales/interlinéaires** (après suppression de 5 décalques en miroir sur `f170v` et `f174v`).

### 1.1 Répartition par main / couche et par type d'élément

| Main / Couche | `<nota>` | `<subst>` | `<signe>` | `<del>` | `<add>` | `<ras>` | `<parag>` | **Total colonne** | **Scholies** | Repassages (`repasse=`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`R1` (T — premier jet)** | — | — | 7 | — | — | — | 2 | **9** *(+ parag. ordinaires)* | — | 2 parag. repassées par `Rrec` |
| **`R1c` (T — autocorrection)** | — | 13 | — | 9 | 10 | — | — | **32** | — | — |
| **`R2` (S2 / B d'Allen, Xe s.)** | 120 | 2 | 7 | — | 19 | 1 | — | **149** | **459** | 28 `<nota>` + 1 `<add>` repassés par `Rrec` |
| **`Rsch` (minuscule marg. f. 162v)** | — | — | — | — | — | — | — | **—** | **2** *(+ 16 à unifier, § 3)* | — |
| **`R3` (correcteur brun-noir, < 1505)** | — | — | — | — | 1 | 5 | — | **6** | — | — |
| **`Rrec` (campagne Juntine, 1516)** | 319 | 8 | 68 *(dont 34 mine)* | 16 *(dont 1 mine)* | 6 | 2 | 1 | **420** | — | **32 repassages au total** |
| **`Rmod` (moderne, post-1516)** | — | — | 1 *(crayon)* | — | — | — | — | **1** | — | — |
| **`R?` (main indéterminée)** | 1 | 162 | 41 | 68 | 20 | 9 | 3 | **304** | — | 1 parag. repassée par `Rrec` |
| **Total** | **440** | **185** | **124** | **93** | **56** | **17** | **6** | **921** | **461** | **32** |

### 1.2 Répartition matérielle par cahier (codicologie des interventions)

Les *Thesmophories* couvrent la fin du **cahier 21** (ff. 162v–166v, 9 pages), l'intégralité du **cahier 22** (ff. 167r–174v, 16 pages) et le début du **cahier 23** (ff. 175r–177r, 5 pages). La densité des couches varie fortement selon les cahiers et la structure dramatique :

| Cahier | Pages | `R1`+`R1c` | `R2` (col.) | `R3` | `Rrec` (total) | `Rrec` / page | Repassages `Rrec` | Repères `mine` | Accents `\`→`/` (`✓`) | Accents supprimés |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Cahier 21** (ff. 162v–166v) | 9 | 10 | 39 | 0 | 175 | **19,4** | 11 | 5 | **16** (1,78/p.) | 8 |
| **Cahier 22** (ff. 167r–174v) | 16 | 25 | 84 | **5** | 128 | **8,0** | 16 | 23 | **23** (1,44/p.) | 20 |
| **Cahier 23** (ff. 175r–177r) | 5 | 6 | 26 | **1** | 117 | **23,4** | 5 | 7 | **2** (0,40/p.) | 8 |
| **Total** | **30** | **41** | **149** | **6** | **420** | **14,0** | **32** | **35** | **41** | **36** |

Deux faits structuraux sautent aux yeux :
1. **Concentration de `Rrec` dans les dialogues rapides** : 19,4 interventions/page dans le cahier 21 (prologue, scène d'Agathon, début de l'assemblée) et 23,4/page dans le cahier 23 (Écho, Euripide, l'Archer scythe), contre seulement 8,0/page dans le cahier 22 (longs discours, parabase, chœurs).
2. **Effondrement des corrections d'accent `\`→`/` dans le cahier 23** : de 1,78/page (cahier 21) et 1,44/page (cahier 22) à **0,40/page** (2 cas sur les 5 dernières pages : `f176v` l. 19 `καλ[ὸ→ό]` et `f177r` l. 6 `γ[ὰ→ά]ρ·`, ce dernier étant le seul en surcharge « `✓` »), exactement au moment où la langue estropiée de l'Archer scythe rend l'accentuation normative caduque.

---

## 2. Architecture complète des sept couches de rédaction (chronologie relative et absolue)

| Couche | Sigle | Datation / *termini* | Encre / matière | Caractères graphiques & fonctions |
|---|---|---|---|---|
| **I. Copie initiale** | `R1` (T) | Milieu–2e moitié du Xe s. (Constantinople) | Brun moyen chaud (B/R ≈ 2,0–2,3 selon la page) | Minuscule « bouclée » régulière, `ϖ`, `κ` en `lc`, `λ` en longue diagonale, `β` ouvert en `u`, `σ` fermé. Aucun nom de personnage (paragraphoi + dicola seuls). Signes marginaux d'appel (`√`, `÷`, `⋎`, ex. f. 162v l. 5, f. 172r l. 12, f. 176r l. 9). |
| **II. Autocorrections du copiste** | `R1c` | Contemporaine de la copie (Xe s.) | Identique à T (ΔB/R ≈ 0) | 32 interventions sûres (10 ajouts, 13 substitutions, 9 suppressions : ex. f. 162v l. 36 `πτήξωμ[αι→εν]`, f. 170r l. 29 `λέλη^θ`, l. 34 biffure de `ἅπασιν`, f. 171v l. 6 `π<add>ό</add>ρον`). Inclut des `β` fermés d'intervention (ex. f. 168r l. 24 `κύ[ν→β]δ᾽`, antérieur à M, encre identique à T). |
| **III. Révision & scholies de S2 (B d'Allen) et bloc minuscule du f. 162v (`Rsch`)** | `R2` / `Rsch` | Xe s., même atelier que T (contemporain ; antérieur à M) | Même famille d'encre brune que T (ΔB/R de 0 à +0,15) | **459 scholies** (+ bloc minuscule du f. 162v, § 3) et **149 interventions** dans le texte : 120 sigles de personnages en petites semi-onciales/suspensions (`ΕΥΡΙ^π`, `ΜΝΗ^σ`, `ΓΥ^Ν`, `ΚΗ^Δ`), **4 suppléments marginaux de vers omis par T** (v. 33 f. 162v, v. 169 f. 164v, v. 647 f. 170r, vv. 1102–1103 f. 175v), lettres d'ordre (`α γ δ β` vv. 27–30). |
| **IV. Correcteur à l'encre brun-noir** | `R3` | **Médiéval tardif ou humaniste précoce, strictement antérieur à M (~1505)** | Brun-noir froid et dense : **ΔB/R = −0,30 à −0,56** (bleu vif en carte B/R) | **6 lieux prouvés** (§ 4), dont **5 réécritures sur grattage profond (`<ras>`)** et 1 ajout en ligne (`ι` de `πόιου`). Signature morphologique propre : **`Π` oncial à barre plate**, **`Κ` oncial en deux temps**. 6/6 copiés par M (~1505). |
| **V. Strates de correction d'accents (« grammairien des accents »)** | `R?` (en partie `R1c`/`R2`/`R3`, en partie post-M) | **Au moins deux phases** : une strate antérieure à M (~1505) et une strate postérieure à M (v. 1505–1516) | Encre plus neutre / vert-olive en Lab pour les ajouts en `✓` ; encre orangée 1516 pour certains (f. 172r l. 5, f. 175v l. 16) | **137 substitutions diacritiques** (74,1 % des 185 `<subst>`), dont **41 grave→aigu (`✓` ou `\ /`)** et **36 suppressions d'accent** (§ 5). |
| **VI. Campagne de l'édition Juntine** | `Rrec` | **1515–1516** (Florence, atelier de Filippo Giunta ; strictement postérieur à M ~1505) | **1) Encre brun-orangé** (ΔB/R = +0,50 à +1,30, rouge vif en carte B/R) ; **2) Mine grise** (`instrument="mine"`, ΔB/R < −0,8, neutre) et encre pâle brun-rose | **420 interventions + 32 repassages** (§ 6) : 319 sigles imprimables (`μ^ν`, `εὐ`, `γϋ`, `σκ`, `κη^δ`), 28 repassages de sigles de S2, 16 suppressions (paragraphoi barrées), **16 touches textuelles/ponctuation directes** (dont `ὀλίγ[ο→ω]ν` v. 443 et `δόλιε` v. 1202), **42 repères de mise en pages** (`a 11`–`d 5`, dont `16` f. 170v et `d 2`/`d 3` f. 176r). Présente dans *Lysistrata* et *Thesmophories*, **absente des *Guêpes* et des *Ecclésiazouses***. |
| **VII. Traces post-1516 et modernes** | `Rmod` + dégradations | XVIe–XXIe s. | Crayon moderne, réactif chimique bleu-vert (< 1904), lavages/abrasions | 1 croix au crayon (`f174v` l. 28 v. 1029), lavages de sigles S2 postérieurs à M (f. 163r vv. 48–52), réactif bleu-vert sur 13 pages, et pâlissements ponctuels entre 1904 et la Classense (§ 7). |

---

## 3. Résolution du problème de `Rsch` (les scholies minuscules du f. 162v)

L'un des résultats majeurs de cette enquête concerne la couche étiquetée `Rsch` dans `ETUDE_GRAPHOLOGIQUE.md` (§ 1.2 et Annexe A), jusqu'ici restreinte aux deux scholies de la marge intérieure du f. 162v (`sch. 19` `λείπει ἡ διά` et `sch. 21` `ἐπειδὴ οὐ πάλαι`). L'examen systématique de toute la page f. 162v confrontée au reste du manuscrit (Classense Tome 1 + Leyde 1904 : *Ploutos* ff. 6v, 14r, 34r ; *Cavaliers* f. 76r ; *Paix* f. 93v ; *Lysistrata* f. 111v ; *Acharniens* f. 128r ; *Ecclésiazouses* f. 177v ; voir [`planche_01_rsch_vs_T_S1_S2.jpg`](graphologie/planches/planche_01_rsch_vs_T_S1_S2.jpg)) établit quatre faits décisifs :

1. **Unité paléographique d'un bloc de 18 scholies sur le f. 162v (`sch. 1–16` + `sch. 19` + `sch. 21`)** : contrairement à l'étiquetage partiel antérieur, les scholies **1 à 16** (marge supérieure et moitié haute de la marge extérieure gauche, vv. 1–25 : `ὁ χορὸς…`, `προλογίζει…`, `ὦ ζεῦ χελιδών…`, `ἔξωθεν ἐν κύκλῳ…`, jusqu'à `ἵνα μὴ περιπατήσῃ`) sont tracées dans la **même petite minuscule anguleuse et espacée** que `sch. 19` et `sch. 21` en marge intérieure (mêmes `δ` bouclé, `λ` court et droit, `ε` raide en `6`, `ν` à haste droite, `π` en `ϖ`, `κ` en `lc`, `σ` rond fermé ; comparer les panneaux **C** et **D** de la planche 1). Ce constat rejoint exactement la liste dressée *de visu* par T. W. Allen (1896, *Journal of Philology* 24, p. 321).
2. **Bascule nette à la scholie 17 (`ΠΡΟϹΕΧΕ· ΑΝΤΙ ΤΟΥ ΜΝΗϹΑΙ`, v. 26)** : sur le panneau **F** de la planche 1, on observe la transition en temps réel. Dès la scholie 15 (`αἱ σοφαὶ ξυνουσίαι…`), quelques formes semi-onciales s'immiscent dans la minuscule ; immédiatement sous `sch. 16` (`ἵνα μὴ περιπατήσῃ`, minuscule), `sch. 17` (`ΠΡΟϹΕΧΕ`) bascule franchement en **semi-onciale S2 standard** (`Π`, `Ϲ`, `Ε`, `Ν`, `Η`), qui règne ensuite sur `sch. 20, 22–28` (y compris `sch. 25` en marge intérieure juste sous le v. 33) et sur les 29 folios suivants.
3. **Exclusion de T et de la 3e main d'Orsini (*Ploutos* 509, f. 6v)** : comparée à la minuscule de T en vers (panneau **A**) et en prose d'hypothèse (*Acharniens* f. 128r, panneau **B**), la minuscule du f. 162v est nettement plus raide, disjointe, dépourvue des longues diagonales plongeantes de `λ`, `μ`, `ν` propres à T. Elle est également distincte de la main de restauration du f. 6v.
4. **Identité photométrique et tachygraphique avec S2 (B d'Allen) — et proximité d'atelier avec S1 (A d'Allen)** :
   - Sur le cliché unique du f. 162v (éclairage identique), l'encre du bloc minuscule (`sch. 1–16` : B/R = 2,09–2,27, G/R = 1,33–1,39 ; `sch. 21` : B/R = 2,184, G/R = 1,348) est **indiscernable** de celle des scholies semi-onciales de S2 sur la même page (`sch. 20, 22, 24, 25, 28` : B/R = 2,16–2,24, G/R = 1,35–1,39). Seule `sch. 18` présente un ΔB/R artificiellement bas (−0,313) parce qu'elle repose sous une tache de réactif bleu-vert.
   - Les deux blocs partagent **exactement le même arsenal tachygraphique et de ponctuation** : clôture `÷` identique (`sch. 2, 8, 9, 15` = `sch. 23, 28`), mêmes `ϗ`, `ʒ́`, mêmes suspensions `^τ`, `^π`.
   - Par ailleurs, les suppléments marginaux de vers de S2 (`v. 33` f. 162v, panneau **E** ; `v. 169` f. 164v, panneau **I** ; `v. 647` f. 170r mixte, panneau **J**) prouvent que S2 maîtrise une minuscule courante à côté de sa semi-onciale. Aux autres débuts de pièces confiés à S2 (*Cavaliers* f. 76r, *Lysistrata* f. 111v, *Ecclésiazouses* f. 177v), S2 commence d'emblée en semi-onciale ; au début des *Thesmophories* (f. 162v), deux hypothèses restent scientifiquement recevables entre deux copistes du même scriptorium : soit **un essai passager de S2 en minuscule** au seuil d'une nouvelle pièce, abandonné dès le v. 26 (hypothèse d'Allen 1896, p. 321, fortement appuyée par l'encre, les compendia identiques et la transition progressive visible dès `sch. 15`), soit une brève collaboration initiale de **S1 (= A d'Allen)** (comparer le panneau **H**, *Ploutos* f. 14r), comme au début de la *Paix* (f. 93v) où A et B travaillent sur le même feuillet.

---

## 4. Recensement exhaustif et datation de la couche `R3` (encre brun-noir)

L'ensemble des **17 `<ras>`** (réécritures sur grattage) et des ajouts en ligne des 30 folios a été contrôlé sur l'image et par mesure photométrique uniforme (cœur érodé hors nuage de grattage, contre T de la même page ; voir [`planche_02_couche_R3.jpg`](graphologie/planches/planche_02_couche_R3.jpg)). Ce crible confirme exactement **6 interventions de la couche `R3`** — deux de plus que le noyau initial de novembre 2026 (`f167v` v. 458 et `f175r` v. 1049 s'ajoutent à `f168r` v. 493, `f170r` v. 646, `f172v` v. 874 et `f173v` v. 939) — et **écarte** les autres grands grattages (`f163r` l. 21 `αι` ΔB/R −0,05 ; `f168r` l. 3 `εῖ` ΔB/R −0,02 ; `f169r` l. 21 `χεσεῖν ποήσω` ΔB/R −0,04 et `ϖ` de T ; `f172r` l. 7 `γα` ΔB/R +0,14).

| # | Folio, l. | Vers | Intervention (`R3`) | Type | Mesure photométrique (cœur érodé) | Traits morphologiques | Témoignage de M (~1505) |
|---:|---|---:|---|---|---|---|---|
| 1 | `f167v`, l. 36 | 458 | `σ` de `σὐνθηματιαίουσ` (sur `οὐν-` ?) | `<ras>` | **ΔB/R = −0,56** (n = 78, AR 0,34) | `σ` fermé dense, violet en Lab | `συνθηματιαίους` → **antérieur à M** |
| 2 | `f168r`, l. 28 | 493 | `κιν` de `κινώμεθα` (sur `ληκ-` ?) | `<ras>` | **ΔB/R = −0,30** (n = 84, AR 0,20) | **`Κ` oncial en deux temps** (`|` + `<`) | `κινώμεθα` → **antérieur à M** |
| 3 | `f170r`, l. 11 | 646 | `ἥκει πάλιν` (sur grattage plus long) | `<ras>` | **ΔB/R = −0,37** (n = 176, AR 0,25) | **`Κ` oncial** + **`Π` oncial à barre plate** | `ἥκει πάλιν` → **antérieur à M** |
| 4 | `f172v`, l. 41 | 874 | `ι` inséré dans `πόιου πρωτέωσ` | `<add>` | **ΔB/R = −0,34** (n = 124) | `ι` droit rigide | `ποίου πρωτέως` → **antérieur à M** |
| 5 | `f173v`, l. 22 | 939 | `ύ` de `ἀποδύσαντα` | `<ras>` | **ΔB/R = −0,45** (cœur isolé) | `υ` sombre et appuyé sur grattage | `ἀποδύσαντά` → **antérieur à M** |
| 6 | `f175r`, l. 4 | 1049 | `πόψετ(αι)` de `οὐκεπόψετ(αι)` | `<ras>` | **ΔB/R = −0,42** sur `επό` (n = 99, AR 0,31) | **`Π` oncial à barre plate** (identique au n° 3) ; compendium `-αι` | `ἐπόψεται` → **antérieur à M** |

**Conclusions sur `R3` :**
- **Unité matérielle et graphique irréfutable** : même encre ferro-gallique brun-noir froide (bleu électrique sur les 6 cartes B/R de la planche 2), même habitude de récrire sur grattage profond (5/6), même `Π` à barre plate (v. 646 et v. 1049) et `Κ` en deux temps (v. 493 et v. 646).
- **Datation** : **6 sur 6 sont copiés par Paolo Canal dans M vers 1505**. `R3` est donc un correcteur byzantin tardif ou humaniste précoce (entre le XIe et le XVe s., certainement avant ~1505), qui dispose d'un texte de contrôle lui permettant de restituer des séquences entières (`ἥκει πάλιν`, `ἐπόψεται`, `κινώμεθα`, `συνθηματιαίους`).

---

## 5. La couche des corrections d'accents (« grammairien des accents »)

Sur les **185 `<subst>`** recensés dans les 30 folios, **137 (74,1 %)** concernent uniquement des diacritiques (contre 48 substitutions de lettres ou de mots) :
- **41 passages du grave à l'aigu** (`\` → `/` soudés en `✓` ou juxtaposés `\ /`, ex. `f168v` l. 21 `παντ[ὶ→ί]`, `f170r` l. 14 `ἐγ[ὼ→ώ]`, l. 26 `καιρ[ὸ→ό]σ`, l. 27 `[ὣ→ὥ]`, `f171v` l. 18 `μοχθηρ[ὸ→ό]ν` ; voir [`planche_03_grammairien_accents.jpg`](graphologie/planches/planche_03_grammairien_accents.jpg)) ;
- **36 suppressions d'accent** par grattage ou biffure fine (ex. `f170r` l. 36 `ἀθέ[ὼ→ω]ν`, `f168v` l. 1 `ητρ[ό→ο]ν`, `f169r` l. 30 `ἀγγελῶν`, `f172r` l. 5 `παραβάλλουσαι`) ;
- **20 corrections de circonflexe**, **6 passages de l'aigu au grave** et **34 autres ajustements diacritiques**.

La confrontation avec la décorrélation Lab (planche 3), la chronologie de M (~1505) et la répartition par cahier révèle que ces retouches ne forment **pas une strate unique**, mais **au moins deux campagnes distinctes** :
1. **Strate pré-1505** : suppressions et corrections déjà reflétées par M (`f169r` v. 579, `f172v` v. 838 `ὑστέραν`, `f175v` v. 1116, `f176r` v. 1127).
2. **Strate post-M / préparatoire à 1516** : plusieurs ajouts d'aigu en `✓` ou `\ /` (tracé fin, teinte plus neutre/vert-olive en décorrélation Lab contre le grave épais et chaud de T, planche 3) ainsi que certaines biffures d'accents sont **absents de M** (`f170r` v. 650 `ἐγὼ` dans M ; `f163r` v. 54 `τάδε… τάδε` dans M) ; quelques corrections d'accents isolées portent même directement l'**encre orangée de 1516** (`f172r` l. 5 `ὰ→α`, l. 10 `ο→ὸ`, `f175v` l. 16 `ί→ὶ`). La chute brutale des `\`→`/` dans le cahier 23 (2 cas sur 5 pages, dont 1 seul `✓` en `f177r` l. 6, contre 39 dans les 25 premières pages) confirme l'intervention d'un lecteur attentif à la prosodie normative devant ponctuation ou enclise, qui renonce face au jargon barbare de l'Archer scythe.

---

## 6. Anatomie complète de la couche de 1516 (`Rrec`, copie d'imprimerie de la Juntine)

La campagne de 1515–1516, menée sur le *Ravennas* même pour composer l'*editio princeps* florentine des *Thesmophories* et de *Lysistrata*, représente **420 interventions propres + 32 repassages** (près de la moitié de toutes les interventions du manuscrit) :

1. **Distribution des rôles (319 `<nota main="Rrec">` + 28 repassages de sigles S2)** : l'éditeur de 1516 comble systématiquement les simples paragraphoi et dicola de T par des sigles imprimables (`μ^ν`, `εὐ`, `γϋ`, `ἀγ`, `χρ`, `κη^δ`, `σκ`, `ἠχ`), repasse 28 sigles pâlis de S2 à l'encre orangée (ex. `f176v` l. 40 `κη^δ`, ΔB/R = +1,30, planche 4 n° 4), barre 16 paragraphoi/marques qu'il refuse et place des chevrons d'insertion (`^` / `ʌ`, ex. `f169r` l. 19, `f175v` l. 42). Sur les rectos, la vérification du débord de pli a permis de récupérer 3 sigles orangés supplémentaires cachés dans le pli du `f169r` (l. 18–20).
2. **Interventions directes sur le texte et la ponctuation (16 cas démontrés)** : l'éditeur de 1516 n'a pas seulement attribué les répliques ; il a corrigé directement le parchemin du Xe siècle en encre orangée :
   - **Émendations de lettres** : `f167v` l. 21 (v. 443) `ὀλίγ[ο→ω]ν` (M garde `ὀλίγον`, planche 4 n° 1) ; `f166r` l. 23 (v. 316) `ὣ→ὃ` ; `f176v` l. 35 (v. 1202) `ο` orangé en surcharge dans `δόλιε` (ΔB/R = +0,84, planche 4 n° 2) ; `f162v` l. 33 (v. 32) `ς` final calqué sur `ἑόρακας` + `;` (planche 4 n° 3).
   - **Diacritiques** : `f166r` l. 2 (`υ→ὐ`), `f172r` l. 5 (`ὰ→α`), l. 10 (`ο→ὸ`), `f173v` l. 16 (`ί᾽`), `f175v` l. 16 (`ί→ὶ`).
   - **Ponctuation** : virgules orangées ajoutées en fin de vers/réplique (`f164v` l. 28, `f165v` l. 1, `f172r` l. 20, `f176v` l. 26).
3. **Repères de calibrage typographique de la Juntine (42 `<signe type="repere">`)** : répartis du f. 164r (`11` = `a 11`) jusqu'au f. 177r (`d 5`), tracés majoritairement à la **mine grise** (`instrument="mine"`, 34 signes + 1 biffure, neutre en carte B/R, planche 4 n° 5) et, sur plusieurs pages (ff. 165v, 171v…), à une **encre pâle brun-rose** (planche 4 n° 6).
4. **Contrôle transversal sur l'ensemble du manuscrit** (planche 4, panneaux **7a–7b**) : la vérification directe des planches couleur du Tome 2 Classense confirme que cette couche orangée (`Rrec`) se retrouve à l'identique dans ***Lysistrata*** (`f. 111v`–`112r`, seule autre comédie imprimée par Giunta en 1516), tandis qu'elle est **totalement absente** des feuillets immédiatement contigus des ***Guêpes*** (`f. 160v`–`161r`) et des ***Ecclésiazouses*** (`f. 177v`–`178r`), déjà imprimés dans l'Aldine de 1498.

---

## 7. Couche post-1516, réactifs chimiques et bilan des pertes matérielles 1904 → Classense

1. **Interventions post-1516 et modernes (`Rmod`)** :
   - **Effacements/lavages postérieurs à M** : les sigles de S2 des vv. 48–52 (f. 163r), encore copiés par Paolo Canal vers 1505 et suivis par la Juntine, ont été lavés ultérieurement.
   - **Réactif chimique bleu-vert** : présent sur 13 folios dans les marges (ex. f. 162v sch. 18, f. 177r sch. 2 et 4) ; déjà visible sur le fac-similé de 1904 (application du XIXe s. pour raviver les scholies pâlies). Il abaisse artificiellement le rapport B/R local et doit être neutralisé dans toute mesure photométrique.
   - **Crayon moderne** : une seule marque assurée dans les *Thesmophories* (`×` au crayon, `f174v` l. 28, v. 1029).
2. **Bilan intégral 1904 (Leyde) → Classense HD sur les 30 folios** :
   L'analyse automatisée des « fantômes 1904 » (recalage local ligne par ligne + filtre d'absorbance sur les 30 folios, `.travail/fantomes_30/fXXX.txt`) couplée aux 30 rapports de vérification adversariale établit un résultat capital pour la conservation du codex :
   - **Dans la colonne de texte de T** : **aucune lettre entière de T n'a disparu depuis 1904** sur les 30 folios des *Thesmophories*. Les seules dégradations matérielles réelles survenues au XXe siècle sont des **pâlissements très localisés de signes fins** (points finaux : f. 165v l. 1, 37, 39, 43 ; f. 168v l. 37 ; f. 175r l. 1 ; esprit de `ἦν` f. 176v l. 40 ; restes d'accents/grattages plus contrastés en 1904 : f. 168v l. 1 `ητρόν`, f. 176r l. 1 `αποκ[έ→ε]κό⟦ι⟧ψ^οι`).
   - **Dans les marges (scholies de S2)** : le fac-similé de 1904 reste indispensable pour les bords extérieurs abrasés ou tachés par l'humidité, où il conserve des lettres et diacritiques aujourd'hui évanescents ou perdus (notamment f. 164v sch. 4, f. 168v sch. 1, 3, 5, 7, 9, 10, f. 176r sch. 3 `ὅπου`).
   - **Faux positifs récurrents écartés** : la confrontation 1904 + superposition en miroir recto/verso a permis d'éliminer plusieurs faux signes pris jadis pour de la ponctuation ou des scholies (ex. décalque en miroir du f. 177r sch. 6 sur le f. 176v l. 16 ; transparence du f. 176v prise pour un dicolon sur le f. 176r l. 20 ; transparence/décalque au f. 177r l. 34).
