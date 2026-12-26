# Cas philologiques du *Ravennas* — dossier

*Demande de l'auteur (novembre 2026), à partir d'un exemple qu'il a relevé sur l'image : au v. 489, κυνδ᾽ corrigé en κύβδ᾽. Relever systématiquement les lieux de ce genre et les instruire. Document de travail, tenu au fil de l'eau.*

## 1. Ce qu'on relève

Un lieu entre dans le dossier quand l'état de R ou de sa tradition apprend quelque chose sur le texte, sur le manuscrit ou sur son histoire :

1. **Correction dans R** dont la leçon première (R^a.c.) est autre chose qu'une faute mécanique : un mot ou une forme réels, une variante connue ailleurs, une leçon reprise par un témoin postérieur.
2. **Date relative d'une intervention.** M (Monac. gr. 492, copié sur R par Paolo Canal vers 1505 : `recherche/monacensis_492.md`) et la Juntine (1516, préparée sur R) montrent ce que R portait à ces dates. Une correction déjà copiée dans M est antérieure à 1505 ; une leçon de la Juntine contraire à la correction pose la question de ce que ses éditeurs ont lu.
3. **Variante ancienne** : lemme ou *u.l.* des scholies, papyrus, Souda, lexicographes (Hésychius, Photius, Pollux), différents de R.
4. **Faute révélatrice** : confusion de lettres qui renseigne sur l'écriture du modèle (β en « u » et ν, onciale ou minuscule), itacisme, haplographie, glose entrée dans le texte.
5. **Désaccord des éditeurs sur ce que porte R** (Velsen, Prato, Wilson, Enger…), à trancher sur l'image.
6. **Mot rare ou forme isolée** qu'un lexicographe glose ou que R est seul à donner.

## 2. Méthode

- **Liste des lieux à examiner** : `ravennas/cas/lieux_a_examiner.tsv`, produite par `outils/transcription/lieux_a_examiner.py`. Elle rassemble, vers par vers :
  - ce que rapportent les éditeurs (répertoire critique : R^a.c., R^p.c., R², « a pr. m. », R douteux ; la Juntine, M, les scholies, les papyrus et les testimonia quand ils s'écartent de R) ;
  - les corrections relevées par l'étude graphologique ;
  - les interventions de la transcription.

  La colonne « alerte » signale, en premier lieu, une correction rapportée par un éditeur alors que la transcription n'en porte aucune. C'était le cas du v. 489 : les deux lectures indépendantes ont lu κύβδ᾽ sans voir le ν dessous. La correspondance des numéros de vers y est approximative dans les passages lyriques : la liste indique des lieux à examiner, elle ne conclut rien.
- **Premier geste, pour tout lieu litigieux : les lexiques et les proverbes** (consigne de l'auteur, 20 nov. 2026).
  - *Lexiques* : Hésychius (Latte–Hansen–Cunningham ; texte décodé dans `.sources/corpus/hesychius/gloses.jsonl.gz`, page en image par `python3 outils/corpus/ocr_hesychius.py voir <lettre> <numéro>`), Photius, Souda, *Synagoge*, *Etymologica*, Pollux, Harpocration, Zonaras.
  - *Proverbes* : *Corpus paroemiographorum Graecorum*, Gaisford, Tosi (formes grecques et latines), Bauck (proverbes chez Aristophane), et les équivalents latins (Érasme, *Adages* ; Otto).
  - *Outil* : `python3 outils/corpus/lexiques_proverbes.py <vers>` interroge ces seules sources sur chaque mot du vers, de la leçon de R et des variantes.
  - *Pourquoi* : au v. 489, la glose d'Hésychius (κυνδός, voisine de κυνδάλη) et le proverbe du jeu des chevilles (ἥλῳ τὸν ἧλον, chez Cicéron *clavo clavum*) ont orienté toute l'instruction du cas.
- **Instruction de chaque lieu** :
  - sur l'image (cliché de la Classense, versions améliorées, fac-similé de 1904) ;
  - mains et encres selon `ravennas/GUIDE_TRANSCRIPTION.md` ;
  - date relative par M et la Juntine ;
  - confrontation aux éditeurs, aux scholies, aux lexicographes et aux papyrus.

  Toute référence est vérifiée sur la source.
- **Notice** (§ 3), toujours dans le même ordre : lieu ; ce que porte R ; témoins anciens et tradition imprimée ; lexique ; discussion ; conséquences pour le texte, l'apparat et le commentaire ; pièces.
- La transcription diplomatique est corrigée en conséquence (`ravennas/transcription/fXXX.xml`). L'apparat et le commentaire critique reprennent le cas au moment de l'établissement du texte.

## 3. Notices et index

Les notices sont rangées par page, dans `ravennas/cas/fXXX.md` ; la première, celle du v. 489 (`ravennas/cas/f168r.md`), sert de modèle. L'index ci-dessous est produit par `outils/transcription/index_cas.py` à partir de ces fichiers (titres « ## v. N — … »).

<!-- index : début -->
| Vers | Page | Cas | Notice |
|---|---|---|---|
| v. 1 | f162v | f. 162v, l. 2 : ἄρ από τε (ἄρα πότε) R ; ἆρά ποτε edd. | [`cas/f162v.md`](cas/f162v.md) |
| v. 2 | f162v | f. 162v, l. 3 et marge gauche (scholie au v. 1) : ἀλοῶν R ; ἀλλύοντος dans la scholie | [`cas/f162v.md`](cas/f162v.md) |
| v. 3 | f162v | f. 162v, l. 4 et marge gauche (sch. 6) : οἷόν τι R ; οἷόν τε lemme et glose de la scholie | [`cas/f162v.md`](cas/f162v.md) |
| v. 5 | f162v | f. 162v, l. 6 : πάνθ᾽ ὅσ (aigu) R ; ὃς Juntine, Prato et Wilson « R » | [`cas/f162v.md`](cas/f162v.md) |
| v. 8 | f162v | f. 162v, l. 9 : οὐδἄρ᾽ … δεῖ μ᾽ εὐ (1516) ; « με R » de Prato | [`cas/f162v.md`](cas/f162v.md) |
| v. 18 | f162v | f. 162v, l. 19 : ἀκοὴν δεχοάνης R ; λείπει ὡς Σ^R | [`cas/f162v.md`](cas/f162v.md) |
| v. 21 | f162v | f. 162v, l. 22 et marge inférieure (sch. 28) : οἷόν τε R ; οἷόν γε lemme de la scholie | [`cas/f162v.md`](cas/f162v.md) |
| v. 22 | f162v | f. 162v, l. 23 : ἐμοί R^a.c. → ἐμοὺ R^p.c. | [`cas/f162v.md`](cas/f162v.md) |
| vv. 23–25 | f162v | f. 162v, l. 24–26 : προσμάθοι· μὴ R ; εὐ de 1516 en tête du v. 23 et grattage en tête du v. 25 (répartition de la Juntine) | [`cas/f162v.md`](cas/f162v.md) |
| vv. 27–30 | f162v | f. 162v, l. 28–31 : ordre 27, 29, 30, 28 dans R ; lettres α γ δ β ; M dans l'ordre | [`cas/f162v.md`](cas/f162v.md) |
| v. 29 | f162v | f. 162v, l. 29 : ἐνταῦθ᾽ R ; ἐνθάδε δ᾽ Invernizi, ἐνθάδ᾽ Wellauer et Enger | [`cas/f162v.md`](cas/f162v.md) |
| v. 31 | f162v | f. 162v, l. 32 : ἔστιν τίς ἀγαθων : μῶν … R (sans marque en tête, dicolon intérieur ; ἀγαθων sans accent) | [`cas/f162v.md`](cas/f162v.md) |
| vv. 32–33 | f162v | f. 162v, l. 33 et marge droite : ἑόρακα R (ς de 1516) ; dicolon gratté ; v. 33 omis par T, suppléé par S2, omis par M | [`cas/f162v.md`](cas/f162v.md) |
| v. 34 | f162v | f. 162v, l. 34 : καὶ μέγ᾽ R^a.c. → κα⟦ὶ⟧ μέγ᾽ (κἀμέ γ᾽) R^p.c. ; καὶ μέγ᾽ M ; κἀμέγ᾽ Juntine | [`cas/f162v.md`](cas/f162v.md) |
| v. 35 | f162v | f. 162v, l. 35 : βεαίνηκας R^a.c. → βεβίνηκας R^p.c. (β fait sur un α) | [`cas/f162v.md`](cas/f162v.md) |
| v. 36 | f162v | f. 162v, l. 36 : πτήξωμαι corrigé en πτήξωμεν par T ; signe ‹ au-dessus du π ; παραπτήξωμεν M | [`cas/f162v.md`](cas/f162v.md) |
| vv. 39–42 | f162v | f. 162v, l. 39–42 : λεὼς R ~ λαός Σ^R et Souda ; συγκλεῖσας R^a.c. → συγκλείσας ; ἐπιδημεῖ R ~ ἐνδημεῖ Souda ε 3792 ; μελωποιῶν R ~ μελοποιῶν Souda θ 378 | [`cas/f162v.md`](cas/f162v.md) |
| v. 45 | f163r | f. 163r, l. 5 : λέγεισ R^a.c. → λέγει (σ gratté) ; λέγεις Juntine | [`cas/f163r.md`](cas/f163r.md) |
| vv. 48–52 | f163r | f. 163r, l. 9–15 : sigles de S2 lus par M (vers 1505), imprimés par la Juntine, effacés depuis | [`cas/f163r.md`](cas/f163r.md) |
| v. 50 | f163r | f. 163r, l. 11 : πράμοσ R (aigu), non πρᾶμος (Prato 2001) ; mot isolé | [`cas/f163r.md`](cas/f163r.md) |
| v. 53 | f163r | f. 163r, l. 16 : ἀσπίδας R M Iunt. ~ ἁψῖδας Su. et Σ Ach. ; la scholie de R suppose ἁψῖδας | [`cas/f163r.md`](cas/f163r.md) |
| v. 54 | f163r | f. 163r, l. 17 : τάδὲ … τάδε R^a.c. (M) → τάδὲ … ταδὲ R^p.c. (grave brun-noir) ; τὰ δὲ … τὰ δὲ Iunt. ; τορεύει Su. | [`cas/f163r.md`](cas/f163r.md) |
| vv. 56 et 61 | f163r | f. 163r, l. 19 et 25 : γογγυλίζει, γογγυλίσας R (et Souda) ; gloses μεταστρέφει et συγκάψας de S2 | [`cas/f163r.md`](cas/f163r.md) |
| v. 57 | f163r | f. 163r, l. 20–21 : χοανεύει R (glose χ^ωνεύει de S2) ~ χιανεύει Su. ; λαικάζει, αι sur grattage, avant M | [`cas/f163r.md`](cas/f163r.md) |
| v. 60 | f163r | f. 163r, l. 24 : κατα suscrit, absent de M et de la Juntine ; la glose ἀντὶ τοῦ ἐπὶ τοῦ θριγκοῦ | [`cas/f163r.md`](cas/f163r.md) |
| v. 62 | f163r | f. 163r, l. 26 et sch. 15 : χοανεῦσαι R ; la scholie ὡς εἰς χόανον τὸν πρωκτὸν ἐμβαλεῖν et le χοδανεῦσαι de M. Schmidt | [`cas/f163r.md`](cas/f163r.md) |
| v. 63 | f163r | f. 163r, l. 27 : νέοσγ᾽ὧν R (ὢν corr. ex ὧν, Velsen) ; νέο ἀγὼν Iunt., née de l'écriture de R | [`cas/f163r.md`](cas/f163r.md) |
| vv. 64–78 | f163r | f. 163r, l. 28–42 : sigles de 1516, source de la répartition de la Juntine (Euripide et le Parent intervertis) ; le « μ » du v. 75 ; les scholies des vv. 71 et 74 | [`cas/f163r.md`](cas/f163r.md) |
| v. 80 | f163v | f. 163v, l. 1 : τρίτη στί R (une seule marque) ; lemme de la scholie ; ἐπείπερ ἐστί Nauck (Wilson) | [`cas/f163v.md`](cas/f163v.md) |
| v. 86 | f163v | f. 163v, l. 7 : δί᾽ και᾽ ἂν R ; καὶ Δία δίκαι᾽ ἂν M ; καὶ δίκαι᾽ ἂν Juntine | [`cas/f163v.md`](cas/f163v.md) |
| v. 88 | f163v | f. 163v, l. 9 : τραγωδω‿διδάσκαλον R^a.c. → τραγωδο- R^p.c. ; τραγωδωδιδάσκαλον Juntine | [`cas/f163v.md`](cas/f163v.md) |
| v. 96 | f163v | f. 163v, l. 17 : ποῖο εστὶν οὗτοσ : οὐκκϋ κλούμενοσ R ; οὐκ κυκλούμενος Juntine ; l'esprit de οὑκ- | [`cas/f163v.md`](cas/f163v.md) |
| v. 97 | f163v | f. 163v, l. 18 : ὴ (sans esprit) R ; τυφλός → τυφλὸς et μὲν → μέν (accents corrigés) | [`cas/f163v.md`](cas/f163v.md) |
| v. 100 | f163v | f. 163v, l. 21 : μύρμηκος ἀτραπούς R ; μυρμήκων Souda ; la parépigraphe μινυρισμός (sch. 8) | [`cas/f163v.md`](cas/f163v.md) |
| vv. 105–106 | f163v | f. 163v, l. 26–27 : εὐπίστωσ δὲτοὐμὸν | δαίμονασ ἔχεισ σεβίσαι R ~ ἔχει Souda (σ 178, 183) ; la scholie εὐπίστως ἔχω | [`cas/f163v.md`](cas/f163v.md) |
| v. 107 | f163v | f. 163v, l. 28 : άγε R (sans esprit), précédé d'un blanc ; « ἀλλ᾽ gratté » (Velsen 1883), invisible | [`cas/f163v.md`](cas/f163v.md) |
| v. 117 | f163v | f. 163v, l. 38 : le sigle χρ, de 1516 (absent de M) ; κλήιζουσα R, l'aigu sur l'ι : κληΐζουσα Juntine | [`cas/f163v.md`](cas/f163v.md) |
| vv. 121–122 | f163v | f. 163v, l. 42–43 : παράρυθμεὔρυθμαφρυγίων | δι ανεύματα R ; φρυγίω (sch. 14) et la glose ὀρχήματα (sch. 17) | [`cas/f163v.md`](cas/f163v.md) |
| v. 166 | f164v | f. 164v, l. 2 : sigle gratté devant le vers ; changement de locuteur marqué dans M | [`cas/f164v.md`](cas/f164v.md) |
| v. 169 | f164v | f. 164v, l. 4 et marge extérieure : vers omis par T, suppléé par S2 (ὁ δαὖ ξενοκλ(ῆς)) ; ζενοκλῆς Juntine | [`cas/f164v.md`](cas/f164v.md) |
| v. 171 | f164v | f. 164v, l. 6 : ἅπασ· R (point, sans apostrophe) ; ἀγ de 1516 après ἅπασ ; Ἅπας. Αγ. ἀνάγκη Juntine | [`cas/f164v.md`](cas/f164v.md) |
| v. 172 | f164v | f. 164v, l. 7 : θῶν R (sans ε, trait sur l'ω) ; θ̄ῶν M ; θεῶν Juntine | [`cas/f164v.md`](cas/f164v.md) |
| v. 173 | f164v | f. 164v, l. 8 : sigle gratté ; ἀγ· de 1516 sur le grattage ; vers donné à Agathon dans la Juntine | [`cas/f164v.md`](cas/f164v.md) |
| v. 174 | f164v | f. 164v, l. 9 : ὢν R (grave) ; « ὦν I m., ὢν 2 m. » selon Velsen 1871 ; ὦν R selon Velsen 1883 et Prato | [`cas/f164v.md`](cas/f164v.md) |
| v. 176 | f164v | f. 164v, l. 11 : ἔα μ᾽ εἰπεῖν R ~ ἀλλ᾽ εἰπεῖν βούλομαι, citation du vers dans la scholie de R au v. 500 | [`cas/f164v.md`](cas/f164v.md) |
| v. 178 | f164v | f. 164v, l. 13 : οἷόν τε· R ~ οἷός τε Souda (οι 154, σ 792) ; συντεμεῖν Souda σ 792 | [`cas/f164v.md`](cas/f164v.md) |
| v. 179 | f164v | f. 164v, l. 14 et marge (sch. 6) : κοινὴ R ; κοινῇ Souda ; καινῇ Biset, d'après la glose μεγάλη καὶ θαυμαστῆ | [`cas/f164v.md`](cas/f164v.md) |
| v. 196 | f164v | f. 164v, l. 31 : καὶ γὰρ μαινοίμεθ᾽ ἄν R (premier ἄν omis) ~ καὶ γὰρ ἂν μαινοίμεθ᾽ ἄν Souda υ 709 ; blanc marqué de deux points dans M | [`cas/f164v.md`](cas/f164v.md) |
| v. 198 | f164v | f. 164v, l. 33 : τοῖστεχνάσμασιν R (ligature στ) ~ στενάσμασιν Juntine ~ τεχνάμασιν M | [`cas/f164v.md`](cas/f164v.md) |
| v. 204 | f164v | f. 164v, l. 39 : νυκτερείσια R (forme isolée) ; νυκτερήσια Bothe, Dobree | [`cas/f164v.md`](cas/f164v.md) |
| v. 206 | f164v | f. 164v, l. 41 : βινεῖσθαι R M ~ κινεῖσθαι Juntine ; sigle εὐ de 1516 (Euripide pour le Parent) | [`cas/f164v.md`](cas/f164v.md) |
| v. 426 | f167v | f. 167v, l. 4 : ὦ κότριψ᾽ R (crase de ὁ οἰκότριψ) | [`cas/f167v.md`](cas/f167v.md) |
| v. 427 | f167v | f. 167v, l. 5 : θριπήδεστα R ~ θριπηδέστατ(α) Su. | [`cas/f167v.md`](cas/f167v.md) |
| v. 428 | f167v | f. 167v, l. 6 : τοῦτο R^a.c. → τούτω R^p.c. | [`cas/f167v.md`](cas/f167v.md) |
| v. 430 | f167v | f. 167v, l. 8 : μίᾶι γέτω R (double accent) ~ μίᾳ γέ τῃ Iunt. | [`cas/f167v.md`](cas/f167v.md) |
| v. 433 | f167v | f. 167v, l. 11 : οὔπω τε R^a.c. → οὐπώποτε R² | [`cas/f167v.md`](cas/f167v.md) |
| v. 437 | f167v | f. 167v, l. 14 : εἰδέας R ~ ἰδέας Su. | [`cas/f167v.md`](cas/f167v.md) |
| v. 443 | f167v | f. 167v, l. 21 : ὀλίγον R^a.c. → ὀλίγων R^XVI ; ἑτέρα γυνή ; ἕνεκ᾽ αὐτῆ | [`cas/f167v.md`](cas/f167v.md) |
| v. 456 | f167v | f. 167v, l. 34 : ἀγρίοισι λαχάνοις (τοῖς om. R) ; αὐτοστραφεὶς R | [`cas/f167v.md`](cas/f167v.md) |
| v. 458 | f167v | f. 167v, l. 36 : σὐνθηματιαίους (σ de R³ sur un οὐν- de T) | [`cas/f167v.md`](cas/f167v.md) |
| v. 489 | f168r | f. 168r, l. 24 : κυνδ᾽ R^a.c. → κύβδ᾽ R^p.c. | [`cas/f168r.md`](cas/f168r.md) |
| vv. 836 et 842 | f172v | f. 172v, l. 2 et 8 : ἦν R (deux fois), non ἢν ; la « correction » du v. 836 | [`cas/f172v.md`](cas/f172v.md) |
| v. 838 | f172v | f. 172v, l. 4 : ὕστερον R^a.c. (accent gratté) → ὑστέραν R^p.c. ; ὑστάτην, variante de la scholie | [`cas/f172v.md`](cas/f172v.md) |
| v. 844 | f172v | f. 172v, l. 10 : τὰδὶ (ταδί) R^a.c. → τοδὶ R^p.c. | [`cas/f172v.md`](cas/f172v.md) |
| v. 846 | f172v | f. 172v, l. 12 : ὁ δ᾽ R, non ὅδ᾽ (Velsen, Prato, Austin–Olson) ; ἰλλὸς R ~ ἴλλος Su. | [`cas/f172v.md`](cas/f172v.md) |
| v. 857 | f172v | f. 172v, l. 23 : μέλανο‿ συρμαῖ ον λεῶν R (deux accents, trait de liaison) ; « mut. in μέλανο συρμαῖον R² » (Velsen) | [`cas/f172v.md`](cas/f172v.md) |
| v. 860 | f172v | f. 172v, l. 26 : σί τ᾽ R^a.c. → σύ τ᾽ R^p.c. ; σοί γ᾽ Zanetti, Gelenius | [`cas/f172v.md`](cas/f172v.md) |
| v. 870 | f172v | f. 172v, l. 36 : ἐλπίδος R Su. ~ ἡμέρας chez les grammairiens ; la scholie et le *Pélée* de Sophocle | [`cas/f172v.md`](cas/f172v.md) |
| v. 871 | f172v | f. 172v, l. 37–39 : εὐρι^π (S2) et ὡς περσεύς (main de 1516) ; Εὐρ· ὡς περσεύς Juntine | [`cas/f172v.md`](cas/f172v.md) |
| vv. 1047–1048 | f175r | f. 175r, l. 3 : ἰ ώ μοι μοί ρασ ἀνέτικτεδαίμων R ; [ι]ω̣ μοιρ̣[ας P.Oxy. 4935 ; ἀνέτικτε / ἄτεγκτε / ἃν ἔτικτε | [`cas/f175r.md`](cas/f175r.md) |
| v. 1049 | f175r | f. 175r, l. 4–5 : οὐκεπόψετ(αι) (couche R3 confirmée sur πόψετ(αι), compendium -αι) ; τίσἐμὸν R → τὶ σεμνὸν M ; παρουσι^α R | [`cas/f175r.md`](cas/f175r.md) |
| v. 1051 | f175r | f. 175r, l. 7 et marge gauche (sch. 2) : τὸν βάρ βαρον R et P.Oxy. 4935 ; la variante διχῶς τ(ὸν)/τ(ὴν) ἄθλι[ο→α]ν | [`cas/f175r.md`](cas/f175r.md) |
| v. 1054 | f175r | f. 175r, l. 10 : λαι μότ᾽μήτ᾽αχη δαιμόνων αἰολαν R ; ἀχηδαιμόνων Juntine ; les scholies (σκοτεινήν et λ̸ ἔσχον) | [`cas/f175r.md`](cas/f175r.md) |
| v. 1056 | f175r | f. 175r, l. 12 : sigle ευρι^π ηχω (S2), barre horizontale sous κηφέα (rattachée à θ̅ο̅ι̅, l. 13) ; Εὐ. Juntine | [`cas/f175r.md`](cas/f175r.md) |
| v. 1057 | f175r | f. 175r, l. 13 : οἱ θ̅ο̅ι̅· (contraction de type *nomen sacrum* θ(ε)οί, comme θ̅ω̅ν̅ vv. 172 et 228) | [`cas/f175r.md`](cas/f175r.md) |
| v. 1059 | f175r | f. 175r, l. 15 : ἐπικοκκάστρ⟦ε⟧ϊα· (R^a.c. = M → R^p.c. = Junt.) ; le point dans ἀντω· δὸσ et la Souda (αὐτῷ δὸς) ; lexiques | [`cas/f175r.md`](cas/f175r.md) |
| vv. 1062–1063 | f175r | f. 175r, l. 18–19 : το σαύτησ R M (τοσαῦτα Junt.) ; ἐλει νῶ σ R (contre Enger) ; dicolon de T, μνη(οσ) orangé de 1516 et [ὑ→ὕ]στερον | [`cas/f175r.md`](cas/f175r.md) |
| vv. 1065–1069 | f175r | f. 175r, l. 21–26 : le prologue d'Andromède (Eur. fr. 114) ; ἀστερ[ό→ο]… διφρε<ύ>ου (l. 23) ; ἱερᾶς ; sigle ηχω (l. 26) | [`cas/f175r.md`](cas/f175r.md) |
| v. 1071 | f175r | f. 175r, l. 28–29 : μέροσ ἐξ⟦ελέγχων⟧έλαχον· (autocorrection R1c) ; réfutation d'un fantôme d'OCR de Velsen 1883 | [`cas/f175r.md`](cas/f175r.md) |
| vv. 1073–1074 | f175r | f. 175r, l. 32–33 : γρ αῦ<σ> (R1c) et στωμυ⟦λ⟧λωμένη· (l. 32) / στωμυλωμένη· (l. 33) ; Brubachiana 1544 contre Grynaeus 1532 | [`cas/f175r.md`](cas/f175r.md) |
| vv. 1076–1081 | f175r | f. 175r, l. 35–43 : paragraphoi barrées (l. 35 et 39, Rrec), πα[υ→ῦ]σαι (l. 39), βάλλ᾽εσκόρακασ· (l. 40), τί τὸ κακόν· (l. 41) et la mise en pages de la scène d'Écho | [`cas/f175r.md`](cas/f175r.md) |
| vv. 1083 et 1087 | f175v | f. 175v, l. 2 et 6 : λαλεῖσ R^a.c. → λαλ[ε]ίσ R^p.c. (sch. 1) ; « ex λαλῖς R² » de Prato au v. 1087 | [`cas/f175v.md`](cas/f175v.md) |
| v. 1086 | f175v | f. 175v, l. 5 : π⟦ρ⟧ωτετο πωνη· R (ρ gratté, bis) ; πωτε M, Πωτετοπωνή Juntine | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1088–1089 | f175v | f. 175v, l. 7–8 : κλαύσαιμι (bis) R M Iunt. ; κακ^κ^ασκι / κακκάσκι R (contre Velsen) et sch. 4 | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1090–1095 | f175v | f. 175v, l. 9–14 : paragraphoi biffées par la main de 1516 (« + »), attribution du v. 1090 (sch. 5) et οὐ κ᾽αἰρήσεισ· (v. 1094, sch. 6) | [`cas/f175v.md`](cas/f175v.md) |
| v. 1097 | f175v | f. 175v, l. 16 : λαλο κα[ί→ὶ] καταρατο γύναικο· (grave orangé de 1516 sur καὶ ; « sine accentibus » de Velsen 1883 ; Juntine en un mot) | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1098, 1107 et 1108 | f175v | f. 175v, l. 17, 24 et 25 : notes de personnage de S2 à l'encre orangée (εὐρι^π ὡς περσεύς, κη^δ ὡς ανδρομε^δ, σκυ^θ), repassage de 1516 et mélectures de la Juntine | [`cas/f175v.md`](cas/f175v.md) |
| v. 1099 | f175v | f. 175v, l. 18 : NOTICE RÉFUTÉE (R porte `δι αμ<unclear cert="moyenne">έ</unclear>σου γὰρ`, avec ligature `υγ`) | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1101–1103 | f175v | f. 175v, l. 20 et marge inférieure : supplément marginal de S2, signe gratté sous —+:— (Allen 1896), omission dans M et texte de la Juntine | [`cas/f175v.md`](cas/f175v.md) |
| v. 1114 | f175v | f. 175v, l. 31 et sch. 15 : τὸ σκυτο μῆ τι· μι κτὸν παίνεται· R (σηντο μήτϊ M) ; κύστο Scaliger / σῦκο Sommerstein ; μικκὸν Bentley / μικρὸ edd. | [`cas/f175v.md`](cas/f175v.md) |
| v. 1115 | f175v | f. 175v, l. 32 : δεῦρο· δεῦρό R M Iunt. et la suspension κόρ(ησ) (ςς), source de κόρεις dans la Juntine | [`cas/f175v.md`](cas/f175v.md) |
| v. 1116 | f175v | f. 175v, l. 33 : ἄνθρωποι R^a.c. (accent biffé en ×) → ἀνθρώποι^σι R^p.c. (déjà dans M) ; sigle εὐ gratté en tête | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1118–1120 | f175v | f. 175v, l. 35–37 et sch. 16–17 : οὐζηλῶσί σε· (ζηλῶ τί σε Juntine), τῶ πρωκτῶ· (circonflexe réel, omis par M), ἐπτόνησασ (ἐπόνησας M) et περανεῖν (sch. 17) | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1122–1124 | f175v | f. 175v, l. 39–41 : ἔσ[θ→τ]᾽ευνὴν et ἐπι[θ→τ]υμεῖσ R (Velsen 1883 confirmé) et l'hapax πρώκτισον | [`cas/f175v.md`](cas/f175v.md) |
| v. 1125 | f175v | f. 175v, l. 42 : δέμασ R M Iunt. (~ δεσμά Grynaeus, Moeris δ 28) ; repentir ^ εὐρ / ʌ de 1516 sur σκ fautif | [`cas/f175v.md`](cas/f175v.md) |
| v. 1126 | f175v | f. 175v, l. 43 : : καὶ παλῆς ἄρα R^a.c. → τὸ κ[α→ε]⟦ὶ⟧παλῆσ ἄρα R^p.c. ; perte du changement de locuteur dans M et la Juntine | [`cas/f175v.md`](cas/f175v.md) |
| vv. 1172–1173 | f176v | f. 176v, l. 4–5 : ἐμὸν⟦γ⟧, εστ[ὶ→ι]ν, ἔφρ[¯(α)ζ]ον et ποεῖν | [`cas/f176v.md`](cas/f176v.md) |
| vv. 1174–1176 | f176v | f. 176v, l. 6–8 : κ᾽ἀνὰκόλπασον (~ κἀνακάλπασον), Τερηδών / Περσικόν et κωμο τίσ (sch. διχ(ῶς) κωμοδρίαν) | [`cas/f176v.md`](cas/f176v.md) |
| v. 1179 | f176v | f. 176v, l. 11 : ὀρ[χ→κ]ῆσι, fausse coupe de 1516 (σκ· / ^) et κωλύσ᾽ἐγώ | [`cas/f176v.md`](cas/f176v.md) |
| v. 1180 | f176v | f. 176v, l. 12 : ἐλα⟦μ⟧πρὸσ et ψυλλο κατ[α→ὰ]τ[ο→ὸ] κώδιο | [`cas/f176v.md`](cas/f176v.md) |
| v. 1185 | f176v | f. 176v, l. 17 : σ[π→τ]εριπὸ, τιτ᾽τὶ᾽ (sch. τὰ τιθθία) et γογγύληι ~ γογγυλί (P.Oxy. 3840) | [`cas/f176v.md`](cas/f176v.md) |
| v. 1187 et l. 20 | f176v | f. 176v, l. 19–20 : κλαυσ[ε]ῖ, faux sigle γϋ de 1516 et parépigraphe (P.Oxy. 3840) | [`cas/f176v.md`](cas/f176v.md) |
| v. 1188 | f176v | f. 176v, l. 21 : τὸ ⟦σ⟧ποστίον (rasure antérieure à M) et décalage de la l. 21 | [`cas/f176v.md`](cas/f176v.md) |
| vv. 1190–1192 | f176v | f. 176v, l. 23–25 : τί οὐκ ἐπιλήσει, surcharge ⟦ο ο ο̣⟧ σκϋ·, repère « — 4 » et μέλις R M ~ μέλι P.Oxy. 3840 | [`cas/f176v.md`](cas/f176v.md) |
| v. 1197 | f176v | f. 176v, l. 30 : κέκ᾽ὠδὲν et συμβήνην R M ~ συβήνην Σ Su. Phot. Hsch. | [`cas/f176v.md`](cas/f176v.md) |
| v. 1198 | f176v | f. 176v, l. 31 : ἔπειτα κ[α→ο]μίζεισ αυτοῖσ, partage des répliques et ἀκουλούτι R M Iunt. | [`cas/f176v.md`](cas/f176v.md) |
| v. 1202 | f176v | f. 176v, l. 35 : δ[ω→ό]λιε (ο orangé de 1516 en surcharge, ΔB/R +0,84) et καλῶσποεῖσ | [`cas/f176v.md`](cas/f176v.md) |
| vv. 1206–1209 | f176v | f. 176v, l. 39–42 : sigles et repassages de 1516 (κη^δ, :), λέλυσο⟦ν⟧ et confrontation avec P.Oxy. 4935 + 5132 | [`cas/f176v.md`](cas/f176v.md) |
| v. 1210 | f176v | f. 176v, l. 43 : τυγά[θ→τ]ριον (grattage du θ) et finale -τριον ~ -τριο | [`cas/f176v.md`](cas/f176v.md) |
| v. 1212 | f177r | f. 177r, l. 2 : ἀπόλωλο᾽· (ἀπόλωλον Junt.) et ἐντευ[θ→τ]ενί· (grattage θ → τ antérieur à M) | [`cas/f177r.md`](cas/f177r.md) |
| v. 1213 | f177r | f. 177r, l. 3–4 : γρᾶι δι᾽, γρᾶίο·, γρᾶ́ιδιο· (doubles accents des l. 1, 3, 7), οὐκ᾽επᾶι νῶ (alerte de Velsen) et ἀρ ταμουξία | [`cas/f177r.md`](cas/f177r.md) |
| v. 1214 | f177r | f. 177r, l. 5 : διέβαλλεμ᾽ὁ γραῦσ· R M Iunt. ~ διέβαλέ μ᾽ ἡ γραῦς Su. δ 892, Eust. ; scholies de S2 | [`cas/f177r.md`](cas/f177r.md) |
| v. 1215 | f177r | f. 177r, l. 6 : ὀρ τῶ σδὲ σὺβή νη᾽στι· καταβηνη᾽σι γ[ὰ→ά]ρ· (συβήνη / συμβήνη / σιβύνη ; surcharge d'accent) | [`cas/f177r.md`](cas/f177r.md) |
| v. 1217 | f177r | f. 177r, l. 9 : τὴνγραῦ ἐρωτᾶσ· ή φερεν R ~ γραῦν … ἣ ᾽φέρεν Su. π 1502 ; monogramme χρ de S2 | [`cas/f177r.md`](cas/f177r.md) |
| vv. 1218–1222 | f177r | f. 177r, l. 8 et 10–15 : stratigraphie des sigles (1516 vs T/M), γέρον → γέρων (v. 1219), repère d 5 et τρέξι de la Juntine (v. 1222) | [`cas/f177r.md`](cas/f177r.md) |
| v. 1224 | f177r | f. 177r, l. 17 : τῆδ᾽ίδ᾽ώξ εισ· R (τῆδ᾽ ἰδ᾽ ὤξεις M, Τῇδ᾽ ἴδ᾽ ὤξεις Iunt. ; erreur commune A = B corrigée sur l'image ; διώξεις Zanetti, διώξει Elmsley, ᾽ς Cobet) | [`cas/f177r.md`](cas/f177r.md) |
| v. 1226 | f177r | f. 177r, l. 19 : τρέχενῦν κατὰτοὺσκόρακασ ἐπουρίσασ (alerte sur τρέχε, coupe τοῦ σκόρακας, lacune métrique) | [`cas/f177r.md`](cas/f177r.md) |
| vv. 1227–1228 | f177r | f. 177r, l. 20 : ἀλλὰπέπυσται· (erreur commune A = B ; πέπαικτ(αι) Σ^R ; πέπαισται déjà Brubachiana 1544), δ᾽ή στι et βαδίζ(ειν) | [`cas/f177r.md`](cas/f177r.md) |
| v. 1231 | f177r | f. 177r, l. 23–37 : ἀνταδοῖτον· (ἀντιδοῖτον Zanetti 1538, ἀνταποδοῖτον Brubachiana 1544), fin sans souscription et passage direct à l'hypothèse de l'*Assemblée des femmes* | [`cas/f177r.md`](cas/f177r.md) |
<!-- index : fin -->
