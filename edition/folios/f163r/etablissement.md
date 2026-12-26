# f163r (vv. 43–79) — établissement du texte et de l'apparat

*Journal d'établissement établi sur la transcription diplomatique vérifiée (`ravennas/transcription/f163r.xml`), les onze notices philologiques instruites sur l'image (`ravennas/cas/f163r.md`), le dossier critique (`edition/donnees/dossiers/f163r.md`), le texte établi de l'auteur (`edition/folios/f163r/texte.tex`, conservé intact) et son commentaire critique (`edition/folios/f163r/critique.tex`), le relevé de M (`edition/donnees/mu2_lieux_tests.tsv`), la recension des testimonia (`recherche/testimonia.md`) et le contrôle direct des éditions primaires dans `.sources/web/editions/`, `.sources/drive/` et `.travail/etablissement_f163r/`.*

*État : `edition/folios/f163r/apparat.tex` rédigé (27 entrées, vv. 44–79) et compilé sans erreur (`bash edition/compiler_folio.sh f163r`) ; 2 propositions formelles (`% PROPOSITION`) soumises au jury.*

---

## 1. Écarts entre `texte.tex` et R

### 1.1. Écarts textuels et de ponctuation significative

| Vers | `texte.tex` (auteur) | R (`f163r.xml`) | M (~1505) & Iunt. (1516) | Source vérifiée de `texte.tex` | Nature / statut |
|---|---|---|---|---|---|
| 45 | `λέγει` | `λέγει` R^pc (σ gratté, main indét.) ; `λέγεισ` R^ac | M `λέγει` ; Iunt. `λέγεις` | R^pc, M ; 1ʳᵉ impr. Fritzsche (1838, p. 16) | Correction ancienne (antérieure à M) ; voir § 3 sur `mu2_lieux_tests.tsv` |
| 50 | `πρανοῦν προτέρους—` | `πράμοσ ἡ μέτεροσ·` (aigu net, non `πρᾶμος`) | M, Iunt. `πράμος ἡμέτερος` | Bibi (d'après Hsch. π 3188 et *Nub.* 562) | Double conjecture de l'auteur (**Proposition 1** : `πρόμος ἡμέτερος—` Brubach. 1544) |
| 52 | `δρυόχους, τιθέναι` | `δρυόχο υστι θέναι` (sans ponctuation) | M `δρυόχους` ; Iunt. `δρυόχοις` | Virgule propre à Bibi (solidaire de v. 50) ; `δρυόχους` R M, Suid. δ 1547, Bas. 1532 | Ponctuation solidaire de la **Proposition 1** |
| 53 | `ἁψῖδας` | `ἀσπίδασ` (sch. 5 : `οἰκούντων`, corr. `οἰκ⟨οδομ⟩ούντων` Bekker) | M `ασπίδας` ; Iunt. `ἀσπίδας` | Suid. δ 1547 (unde χ 297), λ 181 (`ἀψ-`), Σ *Ach.* 79 (`ἀψ-`) ; Bourdin (1545, variante), Portus (1607, `ἀψ-`), Küster (1710, `ἁψ-`), Bentley | Faute phonétique/banalisation de R ; la scholie de R suppose `ἁψῖδας` |
| 54 | `τὰ δὲ … τὰ δὲ` | `τάδὲ … τάδε` R^ac → `τάδὲ … ταδὲ` R^pc (grave brun-noir sur le 2ᵉ) | M `τάδε … τάδε` ; Iunt. `Τὰ δὲ … τὰ δὲ` | Suid. δ 1547, Iunt. (1516) | Coupe/accentuation significative ; corrige l'inversion de Velsen 1883 |
| 56 | `γογγύλλει` | `γογγυλίζει` (gl. `μεταστρέφει` R²) | M, Iunt. `γογγυλίζει` | Porson (*Notae*, 1820, p. 210 ; cf. Hsch. γ 764 `γογγυλεῖν`) | Correction métrique unanime (faute ancienne déjà dans Suid. et Σ *Ach.* 79) |
| 58 | `ἀγροιώτας` | `ἀγριώτασ` | M, Iunt. `ἀγριώτας` | Anon. Par. (ap. Austin 1987, p. 71 ; `-της` sec. Prato), Bentley (*CJ* 14, p. 131), Brunck (1783) | Correction métrique (faute phonétique `οι > ι`) |
| 59 | `ποιητοῦ` | `πο ητοῦ` | M, Iunt. `ποητοῦ` | Portus (1607, p. 768), Wilson (2007) | Normalisation orthographique (cohérente avec le reste de `texte.tex`, qui écrit partout `ποιητ-` ; `ποητοῦ` R M Iunt., Coulon, Prato, Austin–Olson) |
| 60 | `κατὰ` | omis en ligne ; `κατα` suscrit en petite cursive brune (main indét., post-1516 *ut vid.*) | om. M, Iunt. | R^s.l. (1ʳᵉ impr. Invernizi 1794, II, p. 431) ; conj. indépendante de Faber (ap. Austin 1987, p. 71) ; cf. Σ sch. 13 `ἀντι τ(οῦ) ἐπι τοῦ θριγκοῦ` | Omission métrique de R en ligne ; ajout non attribuable à R² |
| 61 | `συγγογγύλας` | `γογγυλίσασ` (sch. 14 : `συγκάψασ`, corr. `συγκάμψας` Bekker) | M, Iunt. `γογγυλίσας` | Enger (1844, p. 16 ; cf. *Lys.* 975 et Σ sch. 14) | Correction métrique unanime (même verbe corrompu qu'au v. 56) |
| 63 | `νέος γ᾽ ὢν` | `νέοσγ᾽ὧ̣ν` (retouche incertaine) | M `νέος γ᾽ ων` ; Iunt. `νέο ἀγὼν` | R, M ; conj. Bentley (*CJ* 14, p. 131), rétabli par Brunck (1783) | La faute de la Juntine (`νέο ἀγὼν`) provient de la ligature `σγ` de R |

### 1.2. Écarts et états des sigles de personnages

Dans ce folio, T (`R¹`) ne nomme aucun personnage : il marque uniquement les changements par une paragraphos (`—`) en début de ligne ou un dicolon (`:`) à l'intérieur du vers. Les sigles anciens de `R²` (S2) subsistent (repassés en 1516) aux vv. 45–46 et ne sont plus connus que par M aux vv. 48b–50b (lavés après 1516). Aux vv. 51a, 57b–58, 63–78, les sigles orangés sont de `R^XVI` (1516), source directe de la Juntine ; ceux des vv. 51a, 57b et 58 ont été effacés après 1516, ceux des vv. 63 et 77 avant l'impression de 1516.

| Vers | `texte.tex` | Marques de T (`R¹`) | Sigles `R²` / `R^XVI` | M (~1505) | Iunt. (1516) | Source vérifiée de `texte.tex` / remarque |
|---|---|---|---|---|---|---|
| 45b | `ΜΝ.` | aucune | `μνησι^λό` (`R²`, repassé) | `μνη^σι` | `Μν·` | `R²`, M, Iunt. |
| 45c | `ΕΥ.` | `—` | `ευ^ρ̣` (`R²`, repassé) | `εὐ^ρ` | `Εὐ·` | `R²`, M, Iunt. (`τί λέγει;` à `Μν.` : Geel 1853, non Reiske) |
| 46 | `ΘΕ.` | `—` | `θερ` (`R²`, repassé) | `θερ^απ` | `Θε·` | `R²`, M, Iunt. |
| 48b | `ΜΝ.` | `—` | `R²` lavé après 1516 | `μνη^σι` | `Μν·` | `R²` (*teste* M), Iunt. |
| 49 | `ΘΕ.` | `—` | `R²` lavé après 1516 | `θερ^απ` | `Θε·` | `R²` (*teste* M), Iunt. |
| 50b | `ΜΝ.` | aucune | `R²` lavé après 1516 | `μνη^σι` | `Μν·` | `R²` (*teste* M), Iunt. |
| 51a | `ΘΕ.` | `—` (tête) | restes orangés (`εὐ` ? `R^XVI`, lavé) | `—` | `Εὐ·` | **Portus (1607, p. 768)** (non Brunck) |
| 51b | `ΜΝ.` | `—` | aucun reste lisible | `—` | `Θε·` | **Zanetti (1538)** (puis Farreus 1542, Brubach 1544, Canini 1548, Portus 1607) |
| 52 | `ΘΕ.` | `—` | aucun | `—` | *(continue `Θε.`)* | **Zanetti (1538)**, Brubach (1544), Leid. (1624), Bentley, Brunck |
| 57b | `ΜΝ.` | aucune | `R^XVI` effacé après 1516 | `—` | `Μν·` | `R^XVI` (effacé), Iunt. |
| 58 | `ΘΕ.` | aucune | `R^XVI` effacé après 1516 | rien | `Θε·` | `R^XVI` (effacé), Iunt. |
| 59 | `ΜΝ.` | aucune | aucun | rien | *(continue `Θε.`)* | **Zanetti (1538)** (puis Farreus 1542, Canini 1548, Portus 1607) |
| 63 | `ΘΕ.` | aucune | effacé avant 1516 | `—` | *(continue `Θε.`)* | **Zanetti (1538)**, Brubach (1544) |
| 64 | `ΕΥ.` | `—` (Velsen 1871) | `εὐ` (`R^XVI`) | `—` | `Εὐ·` | `R^XVI`, Iunt. (unanimité) |
| 66 | `ΘΕ.` | `—` (Velsen 1871) | `θε·` (`R^XVI`) | `—` | `Θε·` | `R^XVI`, Iunt. (unanimité) |
| 70a | `ΜΝ.` | **aucune** | `μν^η` (`R^XVI`) | `—` | `Μν·` | `R^XVI`, Iunt., Zanetti, Küster, Brunck, Velsen, Prato (**Proposition 2**) |
| 70b | `ΕΥ.` | `:` (et `:` en fin de v.) | `εὐ·` (`R^XVI`) | `—` | `Εὐ·` | `R^XVI`, Iunt., Zanetti, Küster, Brunck, Velsen, Prato (**Proposition 2** : `ΘΕ.`) |
| 71 | `ΜΝ.` | `—` (probable) | `μν^η` (`R^XVI`) | `—` | `Μν·` | `Μν.` (71–74) propre à **Bibi** (**Proposition 2** : `ΕΥ.` Zanetti 1538, éd.) |
| 72 | *(continue `ΜΝ.`)* | **`—` nette** | `εὐ·` (`R^XVI`) | `—` | `Εὐ·` | Contraire à la paragraphos nette de T (**Proposition 2** : `ΜΝ.` Zanetti 1538, éd.) |
| 75 | `ΕΥ.` | `—` (probable) | `μ` (`R^XVI`, non biffure) | `—` | `Μν·` | **Zanetti (1538)**, Canini, Portus, Küster (corrige l'inversion de `R^XVI`/Iunt.) |
| 76a | `ΜΝ.` | `—` (Velsen 1871) | `εὐ` (`R^XVI`) | `—` | `Εὐ·` | **Zanetti (1538)**, Canini, Portus, Küster |
| 76b | `ΕΥ.` | `:` | `μ^ν` (`R^XVI`) | `—` | `Μν·` | **Zanetti (1538)**, Canini, Portus, Küster |
| 77 | *(continue `ΕΥ.`)* | aucune | effacé avant 1516 | rien | rien | R, M, Iunt. |
| 78 | `ΜΝ.` | `—` (et `:` après `πῶς`) | `εὐ` (`R^XVI`) | `—` | `Εὐ·` | **Zanetti (1538)**, Canini, Portus, Küster |

### 1.3. Normalisations silencieuses et fautes mécaniques (hors apparat, CONVENTIONS § 2.1)

- **Accents, esprits, élisions, iota adscrit et crases de R** : v. 43 `πνοᾶσ` R^ac → `πνοὰσ` R^pc ; v. 44 `πὸντού` R^ac → `πόντου` R^pc ; v. 46 `γενη`, `κατὰκοιμάσθω` R^ac → `κατακοιμάσθω` R^pc ; v. 65 `πάσηι τέχνηι` ; v. 66 `μὴδὲν ἱ κέτευ·` (sans apostrophe ; M corrigé de `ἱκέτευε`) ; v. 68 `ῥαίδιον` (`ῥάδιον` M) ; v. 69 `ἠν`, `προίη` (sans tréma ni iota) ; v. 75 `ἐστὶν` M ; v. 76 `τῆι δεθ᾽ἡ μέρα` (`θ᾽ ἡμέρᾳ` M, `θ᾽ ἡμέρα` Iunt., crase `θἠμέρᾳ` Bekker/Dindorf) ; v. 77 `εἶτ᾽ … εῖτ᾽ … ευριπίδησ` ; v. 78 `οῦτε` ; v. 79 `ἔσθ᾽` (pour `ἐσθ᾽`).
- **Coquilles ou mélectures d'éditions anciennes** : v. 43 `πνοιάς` Frobeniana (1547, p. 513) jusqu'à Brunck ; v. 47 `τε` Invernizi (1794), à tort attribué à R par Enger (R a bien `τ᾽`) ; v. 59 `τοῦτο` Invernizi (1794, II, p. 431) ; v. 62 `χοανεοῦσαι` Invernizi (1794, II, p. 431) ; v. 63 `γέρων` M^ac et Invernizi ; v. 69 `ἥλιν` Iunt., Bas. (1532) et Gelenius (1547), corrigé `ἥλιον` par Zanetti (1538).

---

## 2. Décisions et propositions

### 2.1. Décisions de maintien du texte établi (`texte.tex`)

- **v. 44 — `κῦμα δὲ` maintenu** : la conjecture `κῦμά τε` d'Austin (*PCPS* 20, 1974, p. 1 ; adoptée par Prato, Austin–Olson et Wilson ; cf. *fluctuque* dans la version latine d'Ellebodius selon Prato) harmonise la série avec `πτηνῶν τε` (46) et `θηρῶν τ᾽` (47), à l'inverse de Blaydes (1880) qui changeait 46–47 en `δὲ … δ᾽`. Cependant `δὲ` est attesté indépendamment par R et par la Souda (ε 3997, reprise par Zon. 941 — et non κ 1278 comme le note Wilson), et la bipartition par l'interruption du v. 45 (`βομβάξ` / `σίγα`) explique naturellement la symétrie en deux couples : éléments inanimés (`ἐχέτω δὲ … κῦμα δὲ`, 43–44) puis animaux (`πτηνῶν τε … θηρῶν τ᾽`, 46–47). Maintien de `δὲ`, avec mention de `τε` en apparat.
- **v. 45 — `ΕΥ. σίγα. τί λέγει;` maintenu** : R^pc (σ gratté avant 1505) et M assurent `λέγει` (contre `λέγεις` R^ac Iunt.), et le sigle ancien `ευ^ρ` de `R²` (attesté par M) garantit l'attribution à Euripide, défendue avec justesse par Austin (1990, p. 13 : Euripide cherche à entendre le Serviteur tandis que Mnésiloque reste dans ses onomatopées `βομβάξ` / `βομβαλοβομβάξ`). En apparat, l'attribution de `τί λέγει;` à Mnésiloque est restituée à Geel (1853, *Mnem.* 2, p. 210), non à Reiske (qui voulait `Θε. τίς λέγει`).
- **v. 53 — `ἁψῖδας` maintenu** : assuré par la tradition indirecte (Souda δ 1547 [unde χ 297], λ 181, Σ *Ach.* 79) et supposé par la scholie de R elle-même (`ὡς ἀπὸ τῶν οἰκ⟨οδομ⟩ούντων`, sch. 5).
- **v. 54 — `τὰ δὲ … τὰ δὲ` et `τορνεύει` maintenus** : l'apparat restitue exactement la stratigraphie de R (`τάδὲ … τάδε` R^ac M → `τάδὲ … ταδὲ` R^pc par grave brun-noir sur le second mot, à l'inverse de Velsen 1883) et note la variante métriquement impossible `τορεύει` de la Souda δ 1547 (`τορείη` λ 181).
- **vv. 56 et 61 — `γογγύλλει` (Porson) et `συγγογγύλας καὶ συστρέψας` (Enger) maintenus** : les deux formes transmises (`γογγυλίζει`, `γογγυλίσας`) sont amétriques mais anciennes (déjà dans la Souda et les scholies) ; le maintien de `καὶ συστρέψας` (supprimé par Cobet comme glose d'après Hsch. γ 764) est appuyé par le parallèle exact de *Lys.* 975 (`ξυστρέψας καὶ ξυγγογγύλας`).
- **v. 57 — `χοανεύει` et `λαικάζει` maintenus** : `χιανεύει` est une faute mécanique de la Souda ; l'examen de R et M montre que la correction `λαικάζει` (`αι` sur grattage) est antérieure à 1505 (`R²` probable), contre Velsen 1871 (« 2 m. »).
- **v. 58 — `ἀγροιώτας` maintenu** : correction métrique nécessaire (Anon. Par., Bentley, Brunck).
- **v. 59 — `ΜΝ.`, `τε` et `ποιητοῦ` maintenus** : `Μν.` remonte dès Zanetti (1538) ; `τε` (supprimé par Enger 1843/1844) est sain (« toi et ton poète ») ; `ποιητοῦ` suit la normalisation orthographique adoptée sur l'ensemble de `texte.tex` (contre `ποητοῦ` R M Iunt., gardé par Coulon, Prato et Austin–Olson, signalé en apparat).
- **v. 60 — `κατὰ` maintenu** : nécessaire au mètre et appuyé par la scholie 13 (`ἀντὶ τοῦ ἐπὶ τοῦ θριγκοῦ`), même si le `κατα` suscrit de R (absent de M et de la Juntine) paraît postérieur à 1516 et non de `R²` (conjecture indépendante de Faber).
- **v. 62 — `χοανεῦσαι` maintenu (pas d'entrée d'apparat)** : unanimité de R, M, Iunt., Moeris χ 21 et Hsch. χ 575, et écho direct du v. 57. Vérification faite sur Blaydes (1880, p. 9) et van Leeuwen (1904, p. 15) : aucun des deux ne mentionne l'hypothèse `χοδανεῦσαι` de M. Schmidt (*Hesych.* IV, p. 291, d'après Hsch. χ 583), qui relève du seul commentaire critique.
- **v. 63 — `νέος γ᾽ ὢν` maintenu** : leçon authentique de R (où le circonflexe `ὧν` ne présente pas de grave sûr) et M ; l'apparat résume la genèse de la vulgate (`νέο ἀγὼν` Iunt. → `νέος ἀγὼν` Zanetti → `νέος ἄγαν` Portus).
- **v. 68 — `ὄντος` maintenu** : `ἐντὸς` (Fritzsche 1838, p. 20) est une conjecture isolée sans suite.
- **v. 69 — `προίῃ θύρασι` maintenu** : construction prégnante idiomatique (Kaibel, Austin 1987, p. 71 ; Prato, Austin–Olson, Wilson) ; `θύραζε` (Zanetti 1538, adopté par Coulon), `θύραισι` (Brunck) et `ποιῇ` (Blaydes, van Leeuwen) sont consignés en apparat.
- **v. 73 — `τουτί.` maintenu** : interrogation indirecte dépendant de `πυθέσθαι βούλομαι` (v. 72) ; la ponctuation en question directe (`βούλομαι· … τουτί;` Thiersch 1832, p. 9 ; Prato 2001 ; déjà `τουτί;` chez Zanetti 1538 et Gelenius 1547) est mentionnée aux vv. 72–73.
- **v. 74 — `χρῆν … κρύπτειν … ἐμόν` maintenu** : `χρῆν` (imparfait d'obligation non remplie : R M Iunt., Suid. κ 1487 FV ; `χρή` AGM) est idiomatique ; `ἐμόν` (R M Iunt., Suid., confirmé par Σ sch. 19 sur la réciprocité de `κηδεστής`) n'exige ni `ἐμέ` (Brunck *in Add.*, Valckenaer ap. Dobree, Velsen) ni `⟨μ᾽⟩` (van Herwerden), le pronom objet étant facilement suppléé après `ἐγὼ` (v. 72).
- **v. 77 (`ζῶν`) et v. 79 (`δικάζειν`) maintenus** : `ζὼς` (Meineke 1860, p. XVII ; *Vindiciae* 1865, p. 145) et `καθίζειν` (Cobet *Nov. Lect.* 1858, p. 645 ; adopté par van Leeuwen) sont des conjectures normalisantes non nécessaires (cf. Soph. *OT* 1045 `ἔστ᾽ ἔτι ζῶν` et [Arist.] *Ath.* 59, 1 `τὰ δικαστήρια … δικάζειν`), signalées en apparat.

---

### 2.2. Propositions de changement soumises au jury (`% PROPOSITION` dans `apparat.tex`)

#### Proposition 1 — vv. 50 et 52 : `πρόμος ἡμέτερος—` et `δρυόχους τιθέναι` (sans virgule)

- **Texte actuel (`texte.tex`)** : v. 50 `πρανοῦν προτέρους—` ; v. 52 `δρυόχους, τιθέναι δράματος ἀρχάς.`
- **Texte proposé** : v. 50 `πρόμος ἡμέτερος—` (Brubachiana 1544) ; v. 52 `δρυόχους τιθέναι δράματος ἀρχάς.`
- **Leçon de R** : l. 11 `πράμοσ ἡ μέτεροσ·` (un seul accent aigu, aucune rature ni trace d'une mécoupure) ; l. 15 `δρυόχο υστι θέναι δράματοσ ἀρχάσ`.
- **Arguments en faveur du changement** :
  1. **Morphologie et lexique** : le verbe `*πρανόω` n'est attesté nulle part en grec. La glose unique d'Hésychius π 3188 (`πραῖνοι· πρηνίζειν. καταστρέφειν`) est elle-même corrompue (Schmidt lit `πραϊνοῖ· πρηνίζει. καταστρέφει`). Même en supposant un verbe contracte tiré du dorien `πρᾱνής`, son sens (« précipiter, renverser ») s'accorde mal avec l'action technique de poser des `δρύοχοι` (chantiers de carène).
  2. **Paléographie** : comme l'établit la notice `ravennas/cas/f163r.md` (§ v. 50), R écrit nettement `πράμοσ ἡ μέτεροσ·` (l'espace après `ἡ` est un blanc interne ordinaire de T). L'hypothèse `πρανοῦν προτέρους` oblige à cumuler deux corruptions indépendantes et lourdes sur deux mots consécutifs (`πρανοῦν` → `πράμος` et `προτέρους` → `ἡμέτερος`), alors que `πρόμος` → `πράμος` n'est qu'une faute d'une lettre (ou même une forme pseudo-dorienne / altérée par assimilation vocalique, cf. Schwyzer I, p. 494 n. 2).
  3. **Syntaxe et ressort dramatique** : avec `πρόμος ἡμέτερος—`, la phrase du Serviteur s'interrompt exactement après le sujet en apposition (`μέλλει γὰρ ὁ καλλιεπὴς Ἀγάθων, / πρόμος ἡμέτερος—`), avant l'infinitif attendu après `μέλλει` ; c'est précisément cette suspension syntaxique qui permet à Mnésiloque d'anticiper l'infinitif par une grossièreté (`μῶν βινεῖσθαι;`), avant que le Serviteur ne reprenne sans heurt sa phrase au v. 52 avec le véritable infinitif (`δρυόχους τιθέναι δράματος ἀρχάς`). À l'inverse, `πρανοῦν προτέρους` fournit déjà un infinitif au v. 50, ce qui rend la reprise par `δρυόχους, τιθέναι` au v. 52 syntaxiquement artificielle (asyndète forcée et virgule insolite).
  4. **Consensus critique** : `πρόμος ἡμέτερος` (Brubachiana 1544, Scaliger) est adopté par la quasi-totalité des éditeurs modernes (Enger, Velsen, Blaydes, Hall–Geldart, Coulon, Sommerstein, Prato, Austin–Olson, Wilson) ; `πρόμος` est parfaitement en situation dans la parodie de langue épico-tragique du Serviteur (`αἰθήρ`, `γλαυκόν`, `πελάθει`, `θριγκοῖς`).
- **Contre-arguments** :
  1. `πρόμος` ne fournit pas de jeu de mots obscène évident pour déclencher `μῶν βινεῖσθαι;` (le rapprochement `πρόμος` / `πόρνος` de Sommerstein est faible ; mais on notera que l'interruption `καὶ λαικάζει` du v. 57 surgit tout aussi brutalement après `καὶ χοανεύει`, à partir de ce que Mnésiloque vient d'apprendre d'Agathon au v. 35, cf. Austin–Olson ad loc.).
  2. `πρανοῦν προτέρους` est une conjecture originale développée longuement par l'auteur dans son commentaire critique (`critique.tex`) et traduite en conséquence.

#### Proposition 2 — vv. 70–72 : réattribution du v. 71 à Euripide (et vv. 72–74 à Mnésiloque), avec réexamen du v. 70

- **Texte actuel (`texte.tex`)** :
  - 70a `ΜΝ. τί οὖν ἐγὼ δρῶ;` / 70b `ΕΥ. περίμεν᾽, ὡς ἐξέρχεται.`
  - 71–74 `ΜΝ. ὦ Ζεῦ τί δρᾶσαι διανοεῖ με τήμερον; / νὴ τοὺς θεοὺς ἐγὼ πυθέσθαι βούλομαι / τί τὸ πρᾶγμα τουτί. τί στένεις; τί δυσφορεῖς; / οὐ χρῆν σε κρύπτειν ὄντα κηδεστὴν ἐμόν.`
- **Texte proposé** (deux options pour le v. 70, identiques pour les vv. 71–74) :
  - **Option 2a (recommandée — respecte toutes les marques de T)** :
    - 70a `ΜΝ.` (Bentley, Blaydes, Austin–Olson) *ou* `ΕΥ.` (Leid. 1624, Invernizi, Coulon, Sommerstein, Wilson) `τί οὖν ἐγὼ δρῶ;`
    - 70b `ΘΕ. περίμεν᾽, ὡς ἐξέρχεται.`
    - 71 `ΕΥ. ὦ Ζεῦ τί δρᾶσαι διανοεῖ με τήμερον;`
    - 72–74 `ΜΝ. νὴ τοὺς θεοὺς … κηδεστὴν ἐμόν.`
  - **Option 2b (minimale — v. 70 inchangé)** :
    - 70a `ΜΝ.` / 70b `ΕΥ.` (conservés) ; 71 `ΕΥ.` (continué) ; 72–74 `ΜΝ.` (Zanetti 1538, Canini, Ellebodius, Küster, Brunck, Velsen, Prato).
- **Témoignage de R** : T n'a pas de marque au début du v. 70, met un dicolon avant `περίμεν᾽`, un dicolon en fin de v. 70, une paragraphos probable au v. 71 (confirmée par le trait de M) et une **paragraphos nette au v. 72** (confirmée par M). Tous les sigles nommés des vv. 70–78 (`μν^η`, `εὐ·`, `μν^η`, `εὐ·`, `μ`, `εὐ`, `μ^ν`, `εὐ`) sont de `R^XVI` (1516) et constituent l'origine exacte de l'inversion d'Euripide et de Mnésiloque dans la Juntine jusqu'au v. 93.
- **Arguments en faveur du changement** :
  1. **Sens dramatique et scholie 18** : au v. 71, la scholie ancienne de `R²` glose `στενάζει φοβούμενος τὰς γυναῖκας` (« il gémit parce qu'il craint les femmes »). Seul Euripide redoute les femmes et sait que son sort se joue « aujourd'hui » (`τήμερον`, v. 71, repris par `τῇδε θἠμέρᾳ` au v. 76) ; Mnésiloque, qui ignore tout encore de l'affaire, réagit aussitôt à ce gémissement aux vv. 72–73 (`τί τὸ πρᾶγμα τουτί. τί στένεις; τί δυσφορεῖς;`). Si Mnésiloque prononçait lui-même le v. 71, son « pourquoi gémis-tu ? » du v. 73 n'aurait aucune amorce textuelle.
  2. **Réfutation de la lecture de la scholie 19 (v. 74)** : l'argument central de `critique.tex` en faveur de `ΜΝ. 71–74` interprète la scholie 19 (`τὸ σημεῖον οὐ μόνον κηδεστὴς ὁ ἐκδιδο[ὺς] ἀλλὰ καὶ ὁ λαμβάνων`) comme portant sur le `σημεῖον` (paragraphos) du v. 72 (« le Parent est celui qui abandonne [la parole] et la reprend »). Or trois témoignages primaires (extraits dans `.travail/etablissement_f163r/`) ruinent cette interprétation :
     - dans les scholies de R, `τὸ σημεῖον` est la formule canonique équivalant à `σημείωσαι` (« remarque », cf. Σ *Plut.* 639, Dübner p. 577 : `Ante πολλοὶ γὰρ in R. legitur τὸ σημεῖον`, et Dindorf chez Dübner p. 508) ;
     - Moeris κ 38 (`κηδεστὰς καὶ τοὺς διδόντας καὶ τοὺς λαμβάνοντας τὰς κόρας Ἀττικοί· πενθεροὺς καὶ γαμβροὺς Ἕλληνες`), Philet. 63, Pollux III 30 et Souda κ 1487 prouvent de façon univoque que `ὁ ἐκδιδούς` et `ὁ λαμβάνων` désignent les deux pôles de l'alliance matrimoniale (le beau-père qui donne sa fille en mariage et le gendre qui la reçoit), et nullement une prise de parole.
  3. **Respect intégral de R (`T`) dans l'option 2a** : attribuer `70b` au Serviteur (`ΘΕ. περίμεν᾽, ὡς ἐξέρχεται.`, en écho direct à son v. 66 `αὐτὸς γὰρ ἔξεισιν τάχα`, avant qu'il ne rentre dans la maison) rend compte de **toutes** les marques anciennes de T sans exception : dicolon avant `περίμεν᾽`, dicolon après `ἐξέρχεται`, paragraphos au v. 71 (`ΕΥ.`), paragraphos nette au v. 72 (`ΜΝ.`). La sous-option `70a ΜΝ. / 70b ΘΕ.` (Bentley, Blaydes, Austin–Olson) préserve en outre l'attribution du v. 70a à Mnésiloque, que l'auteur justifie par l'éthos du personnage (cf. v. 925).
- **Contre-arguments** :
  1. L'attribution de 71–74 à Mnésiloque crée un parallélisme de construction avec les vv. 1–4 (`ὦ Ζεῦ …` suivi d'une question de Mnésiloque à Euripide), argument esthétique défendu dans `critique.tex`.
  2. Dans l'option 2a (`70a ΜΝ.`), l'absence de paragraphos de T en tête du v. 70 doit être acceptée (omission banale dans R, cf. vv. 45b, 50b, 57b, 58, 59) ; dans l'option 2b (`70b ΕΥ.`), la paragraphos de T au v. 71 reste inexpliquée.

---

## 3. Attributions vérifiées et corrigées

Toutes les attributions retenues dans `apparat.tex` ont été vérifiées sur les éditions primaires (`.sources/web/editions/`, `.sources/drive/`, `.travail/etablissement_f163r/`). Le tableau ci-dessous recense les corrections majeures apportées à l'apparat antérieur de l'auteur et aux éditions de référence (Enger, Velsen, Prato, Wilson), ainsi que les points qui demeurent `[à vérifier]`.

| Vers | Lieu | Attribution ou lecture antérieure | Constat vérifié sur source primaire |
|---|---|---|---|
| 44 | `δὲ` (Souda) | Wilson 2007 : « Su. κ 1278 » ; auteur (testimonia) : « Suid. ε 3792 » | **Suid. ε 3997** (Adler II, p. 493, image `adler2_p493.png` : `κῦμα δὲ πόντου μὴ κελαδείτω γλαυκόν`, reprise par Zon. 941). Suid. κ 1278 ne cite que le lemme `Κελαδείτω`. |
| 45 | `λέγει` / `λέγεις` | Velsen 1871 (p. 25, 31) : `ς` ajouté par 2 m. (1516) ; Prato 2001 : « `λέγει R²` » ; `mu2_lieux_tests.tsv` : correction postérieure à M | **R^pc (σ gratté, main indéterminée)**, déjà dans M (~1505) ; `λέγεις` est R^ac et Iunt. (1516). Le lieu n'est pas probant pour dater la couche de 1516 (`ravennas/cas/f163r.md`). [Lieu exact de la conjecture `λέγει` chez Hermann et Reisig, rapportée par Fritzsche 1838 p. 16 et Enger 1844 p. 13 : **à vérifier** ; première impression : Fritzsche 1838, p. 16.] |
| 45 | `τί λέγει;` à `Μν.` | Velsen 1883, Prato 2001 : « Reiske » | **J. Geel** (*Mnemosyne* 2, 1853, p. 210, vérifié sur scan) ; **Reiske** proposait `τίς λέγει` pour le **Serviteur** (vérifié dans Invernizi t. VIII, 1821, p. 504, `inv8_315.png` : `τίς λέγει … sunt verba servi, non Euripidis. Reisk.`). |
| 47 | `τ᾽` | Enger 1844 : « `τε` edidit Invernizius, ex R. sine dubio » | R porte nettement `τ᾽` avec apostrophe (`f163r.xml`, l. 7). |
| 50 | `πράμος` | Prato 2001 : « `πρᾶμος R` » (circonflexe) | R porte nettement **`πράμοσ`** avec un seul accent aigu (`f163r.xml`, l. 11), compatible avec la scansion brève. |
| 50 | `πρόμος` | Enger 1844, Velsen 1883, Coulon : « Scaliger » ; Wilson 2007, auteur : « Grynaeus » | **Brubachiana (Francfort, 1544, f. 241r, `brub495_haut.png`)**, qui réimprime la préface de Grynaeus († 1541) : Bâle 1532 (Cratander, `bas447_zoom.png`), Zanetti 1538, Wechel 1540 et Farreus 1542 portent tous `πράμος`. Repris par Canini (1548), puis Scaliger (*Notae*, 1624/1670, p. 928). |
| 51 | `Θε.` (51a) / `Μν.` (51b) | Enger 1844 : rapporté à Brunck | **`Μν.` (51b)** déjà dans **Zanetti (1538)** (puis Farreus 1542, Brubach 1544, Canini 1548) ; **`Θε.` (51a)** déjà dans **Portus (1607, p. 768)** ; les deux réunis dans **Leid. (1624) / Amst. (1670, p. 754)**. |
| 52 | `Θε.` | Enger 1844 : « Mnesilocho editiones ante Brunckium » | **`Θε.` déjà dans Zanetti (1538)**, Farreus (1542), Brubach (1544), Canini (1548) et **Leid. (1624) / Amst. (1670, p. 754)** ; seuls Portus (1607), Küster (1710) et Bergler (1760) omettaient le sigle. `δρυόχους` déjà rétabli (contre `δρυόχοις` Iunt.) dans **Bâle 1532** (`bas447.png`). |
| 53 | `ἁψῖδας` | Enger 1844 : Bentley ; Prato 2001 : Küster | Déjà signalé par **Bourdin (1545)** ([original, p. 10](../../../recherche/bourdin_1545.md), `ἄλλοι δ᾽ ἀναγινώσκουσι ἀψίδας τῶν ἐπῶν`, puis `ἀψίδας ἐπῶν`, avec `ἀσπίδας` dans le vers), **imprimé dans le texte par Portus (1607, p. 768 : `ἀψῖδας`)**, puis avec esprit rude par **Küster (1710, p. 479 : `ἁψῖδας`)**, et par Bentley (*CJ* 14, p. 131), d'après Suid. δ 1547 (unde χ 297), λ 181 et Σ *Ach.* 79. |
| 54 | `τάδὲ … ταδὲ` | Velsen 1883 : corrige le 1ᵉʳ `τάδε` (`R²`), laisse le 2ᵉ non corrigé | **Inverse de l'image** (et de Velsen 1871, p. 25) : T a écrit `τάδὲ … τάδε` ; c'est le **second** mot qui est corrigé (`ταδὲ`) d'un grave brun-noir de main indéterminée (`R³` ?). |
| 56 | `γογγύλλει` et conjectures | Auteur (apparat) : `γογγύλίζει` (accent fautif), omet Suid. δ 1547, λ 181, Σ *Ach.* 79 | R a `γογγυλίζει` ; `γογγύλλει` vérifié chez **Porson (*Notae*, 1820, p. 210)** ; `γογγυλέει` **Brunck (1783, p. 78, 85)** ; `γογγυλίει` **Hermann** (ad *Nub.* 992 ed. I, cité par Fritzsche 1838, p. 17) ; `γογγυλλεῖ` **Fritzsche (1838, p. 18)** ; `γογγρύζει` **Bentley** (*CJ* 14, p. 131) et `γογυλίζει` (*ad Hor. AP* 441, ap. Porson p. 210) ; `γογγλίζει` **Reisig** (*Coniect.*, 1816, p. 28) ; `γογγύζει` **Thiersch (1832, p. 7)**. |
| 57 | `λαικάζει` | Velsen 1871 : `αι` in ras. « a 2 m. » (1516) | Déjà dans M (~1505) : correction antérieure à 1505 (`R²` probable à l'encre). |
| 58 | `ἀγροιώτας` | Enger, Velsen, Prato : Bentley (`-της Anon. Par.` Prato) ; Wilson, auteur : Anon. Par. | **Anon. Par.** (début XVIIᵉ s., en marge de Raphelengius 1600, p. 526, BnF Rés. Yb 739, rapporté par Austin 1987, p. 71 ; Raphelengius imprime bien `ἀγριώτας`, vérifié sur scan ; `-της` selon Prato), puis **Bentley** (*CJ* 14, p. 131) et **Brunck** (1783, p. 78, 87). |
| 59 | `Μν.` | Velsen 1883 : omet la source ; `om. RG` | **Zanetti (1538)** (`zanetti1538_p469.png`), puis Farreus (1542), Canini (1548), Portus (1607). |
| 60 | `κατὰ` | Velsen 1871/1883, Prato 2001 : `R²` ; Wilson 2007 : `manus coaeva` | Petite cursive brune, absente de M (qui copie pourtant les 18 suscriptions de `R²`) et de Iunt. : ajout **postérieur à 1516** (*ut vid.*), publié pour la première fois d'après R par **Invernizi (1794, II, p. 431)**, conjecturé indépendamment par **Faber** (BnF Rés. Yb 740, ap. Austin 1987, p. 71). `διὰ` vérifié chez **Küster (1710, *Notae*, p. 217)** et **Brunck (1783, p. 79, 87)** ; `τοῦ ⟨τε⟩` chez **Bentley** (*CJ* 14, p. 131) ; `ἐς τοὺς θριγκούς` chez **Blaydes (1880, p. 9)**. |
| 61 | `συγγογγύλας` et conjectures | Prato 2001 : « `γογγυλήσας` Fritzsche », « `καὶ γογγυλίσας` Bentley » ; Enger : « `συγγογγυλίσας` Brunck » | `συγγογγύλας` **Enger (1844, p. 16)** (absent d'Enger *RhM* 2, 1843) ; **Brunck (1783, p. 79, 87)** écrit `ξυγγογγυλίσας` ; **Fritzsche (1838, p. 18)** écrit `γογγυλλήσας` (avec deux `λ`, contre la coquille de Prato) ; `καὶ συστρέψας` del. **Cobet** (*Mnem.* 2, 1853, p. 210 ; *Var. Lect.* p. 375–376). **`καὶ γογγυλίσας Bentley` : absent de *CJ* 14 (1816, p. 131) — [à vérifier sur l'exemplaire annoté BL 676.h.13]**, écarté de `apparat.tex`. |
| 63 | `Θε.`, `νέος ἄγαν` | Brunck : « nescio quis alius `νέος ἄγαν` » ; Velsen : omet la source de `Θε.` | **`Θε.` rétabli dès Zanetti (1538)** (`zanetti1538_p470.png`), qui corrige `νέο ἀγὼν` (Iunt.) en `νέος ἀγὼν` (suivi par Canini 1548 et Raphelengius 1600) ; **`νέος ἄγαν` apparaît chez Portus (1607, p. 768)**. `νέος γ᾽ ὢν` conjecturé par **Bentley** (*CJ* 14, p. 131) et rétabli d'après M par **Brunck (1783, p. 79, 87)**. |
| 69 | `θύραζε` | Prato, Wilson : Zanetti | **Confirmé sur Zanetti (1538, `zanetti1538_p470.png`)** ; `θύραισι` vérifié chez **Brunck (1783, p. 79, 88)** ; `ποιῇ` chez **Blaydes (1880, p. 9)** et van Leeuwen (1904, p. 16). |
| 70 | `Εὐ. / Θε.` et `Μν. / Θε.` | Prato 2001 : « `Εὐ. et Θε.` Scaliger ; `Μνη. et Θε.` Blaydes » ; Enger 1844 : « Invernizi, Bentley, Dobree » | **`Εὐ.` (70a) et `Θε.` (70b)** se trouvent dans le texte de **Leid. (1624)** (= réimpr. Amst. 1670, p. 754–755, « éd. Scaliger », et non dans les *Notae* de Scaliger p. 928 ; repris par Invernizi 1794, II, p. 432, et Dobree *Adv.* II, p. 237). **`Μν.` (70a) et `Θε.` (70b)** remontent à **Bentley (*CJ* 14, p. 131, sur la Frobeniana : `lege ΘΕ. περίμεν᾽`)**, comme le reconnaît Blaydes lui-même (1880, p. 9), avant Austin–Olson (2004). |
| 71–78 | Rétablissement des répliques (`Εὐ.` 71, `Μν.` 72–74, `Εὐ.` 75, `Μν.` 76a, `Εὐ.` 76b, `Μν.` 78) | Enger 1844, Velsen 1883 : Küster (1710) ; Prato 2001 : Ellebodius (fol. 132r) ; Prato et auteur : « R » pour les sigles inversés de 1516 | **Déjà intégralement rétabli par Zanetti (1538, `zanetti1538_p470.png`)** — 39 ans avant la mort d'Ellebodius († 1577) et 172 ans avant Küster (1710) — puis suivi par Farreus (1542) et Canini (1548). Dans R, les sigles inversés sont de **`R^XVI` (1516)**, non de R (`T`). Au v. 75, le trait orangé est un **`μ`** de `R^XVI` (source de `Μν·` Iunt.), et non une biffure de paragraphos (corrige Velsen 1871, p. 9, `mu2_lieux_tests.tsv` et l'inventaire graphologique). |
| 74 | `ἐμέ`, `⟨μ᾽⟩`, `ἐμοί` | Enger : Brunck ; Prato, Wilson : Valckenaer (ap. Dobree) ; Wilson : van Herwerden | **`ἐμέ`** publié par **Brunck (*in Addendis*, 1783)** et attribué conjointement à Brunck et **Valckenaer** par **Dobree (*Adv.* II, p. 237 = Wagner p. 239)** ; **`ἐμοί`** vérifié chez **Bergk (*Praef.*, p. XII)** ; **`με κρύπτειν σ᾽`** chez **van Leeuwen (1904, p. 17)** ; **`κρύπτειν ⟨μ᾽⟩`** de **van Herwerden** (*Mnem.* 32, 1904, p. 271 : revue non locale **[à vérifier]**, mais renvoi explicite de van Herwerden dans *Vindiciae*, 1906, p. 83, et cité par Wilson 2007). |
| 77 | `ζὼς` | Blaydes, van Leeuwen : Meineke | Vérifié chez **Meineke (1860, t. II, p. XVII ; *Vindiciae*, 1865, p. 145)**. |
| 79 | `καθίζειν` | Blaydes, van Leeuwen : Cobet | Vérifié chez **Cobet (*Novae lectiones*, 1858, p. 645)**, adopté par van Leeuwen (1904, p. 17). |
