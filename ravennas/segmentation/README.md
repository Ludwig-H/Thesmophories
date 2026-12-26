# Lire les 30 pages du *Ravennas*

Les clichés de la Biblioteca Classense représentent les ff. 162v–177r du
ms. 429. Les références du commentaire de travail se rapportent aux
**lignes d'écriture du manuscrit** (attribut `n` de `<l>` dans
[la transcription](../transcription/)). Les numéros incrustés dans les noms
des JPEG ne donnent qu'une première approximation des bornes de vers.

## Feuilleter et vérifier

Depuis la racine du dépôt, avec Python 3 et Pillow, exécuter

```sh
python3 outils/images/relecture.py
```

Ouvrir ensuite `.travail/relecture/index.html` dans un navigateur. Les clichés
sont lus sur disque, sans connexion ni serveur. Le fichier `index.tsv` du même
dossier donne en parallèle les coordonnées à réutiliser dans un script.
Relancer la commande après une modification des XML. Le programme ne
modifie ni les images d'origine, ni les transcriptions, ni la segmentation.

- Le **numéro du vers** mène à la ligne portant ce numéro dans le XML.
  Il peut y en avoir plusieurs (1080). Les numéros 723 et 1138 n'ont
  pas de ligne propre. Une ligne sans numéro peut porter la suite d'un
  vers. Quand le vers est en marge (647, 1102–1103), on arrive à la ligne
  d'insertion et au détail de la marge.
- Cliquer sur le cliché réduit, ou choisir la ligne dans la grille. Un lien
  comme `index.html#f171r-3` se rouvre à cette ligne. Les flèches suivent
  le fil de la pièce et franchissent les changements de page. Le parcours
  peut se limiter aux ancres de scholies, aux ajouts marginaux ou aux lignes
  comportant `unclear` ou `gap`.
- Lire d'abord à l'œil. **T** ouvre ensuite le texte balisé avec les notes
  de la ligne et des scholies. Le contenu affiché suit le XML, y compris les
  suppressions, additions, doutes, abréviations et attributs de correction.
  La sérialisation peut différer par l'espacement des balises. Pour citer
  le fichier, retourner à l'original.
- **M** montre les marges. Élargir le voisinage pour suivre les notes longues.
  Les chiffres à gauche des bandes viennent de la transcription. Les coordonnées
  au survol sont celles du cliché couleur, en pixels, comptées du coin supérieur
  gauche. La planche de 1904 apparaît en dessous quand elle a été recalée dans
  `.travail/relecture_1904/fXXX/1904_aligned.png`. Elle constitue un second
  état photographique du même témoin. Les déformations locales et les pleins
  amincis par la phototypie demandent un retour à la photographie couleur.

Pour emporter l'outil sur un autre ordinateur, `python3 outils/images/relecture.py
--archive` produit aussi `.travail/relecture/Ravennas.zip`. Décompresser
l'ensemble et ouvrir `index.html`. Cette copie de travail contient les
30 clichés couleur du dépôt et le XML de travail au jour de la génération.
Les phototypies recalées restent dans l'espace de travail d'origine.

Pour un contrôle hors navigateur, par exemple de la coupe après μεταβαλοῦ-,

```sh
python3 outils/images/relecture.py --planche f171r:1-5 --largeur 1800
python3 outils/images/relecture.py --planche f170r:9-12 --marges --comparer
python3 outils/images/relecture.py --verifier
python3 outils/images/test_relecture.py
```

La première commande produit une planche continue de la colonne sans texte
suggéré. La deuxième inclut le v. 647 dans la marge à hauteur de l'interligne
9/10 et exige la présence de la planche de 1904 recalée. Les deux dernières
vérifient les correspondances et les sorties. Aucun contrôle géométrique ne
valide une lecture de lettre.

## Correspondance vérifiée sur les clichés

L'outil [relecture.py](../../outils/images/relecture.py) applique les
observations du [guide, § 2.1](../GUIDE_TRANSCRIPTION.md). Les JSON restent
les mesures d'origine. Les centres des cinq lignes sans bande propre ont
été repérés sur le cliché couleur. Une boîte comprend toujours les abords
pour que les signes et les hastes qui dépassent restent visibles.

| Page | Segments bruts | Lignes XML | Correspondance |
|---|---:|---:|---|
| f. 168r | 42 | 43 | Ajouter la dernière ligne, v. 508, centre y ≈ 2195. |
| f. 171r | 42 | 43 | L. 3, v. 724, y ≈ 498. Les segments 3–42 donnent les l. 4–43. Le trait final va jusqu'à x ≈ 705. |
| f. 175v | 45 | 43 | Segments 1–43 à leur rang. Les deux autres n'englobent que la fin des deux lignes de la marge inférieure. L'ajout entier (vv. 1102–1103) se lit sous la l. 20 dans le XML. |
| f. 177r | 34 | 37 | Ajouter les l. 4 et 8 (répétitions d'Ἀρταμουξία, y ≈ 544 et 727) et la l. 25 (titre, y ≈ 1480). Le segment 18 coupe la l. 20 avant sa fin. Le 22 correspond au bandeau, après une réglure vide. Le 23 correspond à la l. 26, début de l'hypothesis. |

Les 26 autres pages ont le même nombre de segments et de lignes XML.
Le nombre de départs de vers n'entre pas dans ce calcul. Le second
encadrement affiché aux ff. 162v l. 33, 164v l. 4, 169v l. 38, 170r l. 11,
175v l. 20 et 176v l. 15 couvre les six lignes avec ajouts marginaux.
Il inclut aussi les petits ajouts μεντοι et τὼ en tête de ligne.

## Segmentation géométrique d'origine

1. [segmenter.py](../../outils/images/segmenter.py) mesure l'inclinaison
   et le pas des lignes à partir des composantes du masque d'encre. Les
   bandes de la colonne ont un espacement plus régulier que les scholies.
   L'ajustement local fournit pour chaque segment une droite
   `y = a + b × x`, des boîtes et une découpe. Les composantes restantes
   sont regroupées par proximité. Les paramètres du calcul figurent
   dans le champ `parametres` du JSON de chaque page.
2. [decouper.py](../../outils/images/decouper.py) redresse et agrandit
   les bandes et tuiles dans `.travail/decoupes/`.
   [triptyques.py](../../outils/images/triptyques.py) met en regard des
   variantes de contraste. Ces deux scripts numérotent **les segments**.
   Conserver ce rang quand on décrit les anciennes découpes de travail.
3. [recadrer_facsimile.py](../../outils/images/recadrer_facsimile.py)
   produit les recadrages destinés à l'impression. Les coordonnées de la
   relecture renvoient toujours aux clichés entiers du dossier
   `dossier_ravennas_thesmophories/folios_individuels_ff162v-177r/`.

Les repères manuels dépendent des dimensions et de l'ordre des fichiers du
dépôt. Après toute nouvelle segmentation, exécuter les contrôles ci-dessus
et reprendre sur la photo les cas du tableau. Une fin de ligne, un sigle ou
une glose peuvent dépasser la boîte, même quand les comptes coïncident.
