# Potence photo STeaMi

Potence imprimée en 3D qui tient la tête d'une caméra de document à 116 mm
au-dessus d'une carte STeaMi posée à plat. Chaque photo a ainsi le même
cadrage, et la carte se change en quelques secondes.

## Sommaire

- [Principe](#principe)
- [Matériel](#matériel)
- [Impression](#impression)
- [Montage](#montage)
- [Réglage de la hauteur](#réglage-de-la-hauteur)
- [Prise de vue](#prise-de-vue)
- [Flasher en SWD, carte posée](#flasher-en-swd-carte-posée)
- [Câble Jacdac](#câble-jacdac)
- [Plans cotés et STEP](#plans-cotés-et-step)
- [Modifier le modèle](#modifier-le-modèle)
- [Essais des capteurs](#essais-des-capteurs)

## Principe

La potence sert de banc de test : la caméra contrôle visuellement la carte
pendant les essais des briques logicielles. Elle se compose de trois pièces
assemblées une fois pour toutes, et d'un support interchangeable propre à
chaque type de carte :

- **le bras** (`stl/bras.stl`) : une empreinte de la tête de caméra. La
  tête y repose à plat, côté objectif, ce qui garantit son horizontalité.
  L'anneau lumineux passe par l'ouverture ronde. La patte de la tête est vissée
  sur le plot, avec un écrou captif.
- **le poteau** (`stl/poteau.stl`) : il porte le bras. Il se termine en bas
  par une semelle emboîtée dans le socle et vissée par le dessous. C'est la
  seule pièce qui fixe la hauteur de la caméra : en cas d'erreur de hauteur,
  il suffit de le réimprimer.
- **le socle** (`stl/socle.stl`) : il remplit tout le champ de la caméra et
  sert de fond aux photos. Il est commun à toutes les cartes.
  - Un logement, ouvert du côté opposé au poteau et du côté du bout arrondi
    de la carte, reçoit le support de la carte.
  - Deux pions placent le support au dixième de millimètre.
  - Dans la bande du bas du champ, deux creux reçoivent les repères du banc :
    une boussole Ø 20 et un niveau à bulle 32 × 7.
  - La batterie LiPo se range dans une poche hors du champ.
  - Il n'y a ni aimant ni acier près de la carte, pour ne pas fausser le
    magnétomètre ni la boussole.
- **le support V1c** (`stl/support-v1c.stl`) : il se pose dans le logement,
  sur les pions, et tient par son poids. La carte se pose dans sa cuvette et
  repose par les bords du circuit sur un rebord.
  - Le creux sous la carte loge les composants du dessous (buzzer de la V1c,
    connecteurs Grove de la V1b).
  - Des rainures laissent passer le câble USB-C, la pince SWD sur J8 et un
    câble Jacdac sur J5 ou J6, carte posée.
  - Le fil de la batterie rejoint la poche du socle par un tunnel.
  - D'autres supports (V1a, V1b, micro:bit, V2, V1c « usine » avec pointes
    pogo) se poseront sur les mêmes pions.

Le bras sert aussi de **gabarit d'essai** : l'imprimer en premier permet de
vérifier l'ajustement de la tête avant de lancer le socle et le poteau,
plus longs à imprimer. De même, `stl/gabarit-carte.stl` reproduit la cuvette seule (toute la
épaisseur du support, 6 mm autour de la carte) pour vérifier l'ajustement de la
carte.

Les cotes de la tête sont dans [`releves.md`](releves.md), celles de la carte dans
[`commun/releves.md`](../commun/releves.md).

À la place du support V1c, le logement reçoit aussi un
[plateau de rangement](../rangement-cartes/README.md) avec sa carte, ou la
[table Jacdac](../table-jacdac/README.md) avec un montage.

Les pièces du premier tirage (avant le 2026-11-30) sont toutes à réimprimer :
la tête réelle est plus petite que celle des premières cotes, et le poteau se
rapproche de l'objectif avec elle.
Le support interchangeable ne demande de réimprimer que le socle et le support :
le poteau et le bras ne changent pas.

## Matériel

- la tête d'un visualiseur KB-700, détachée de son bras. Ce modèle est vendu sous
  plusieurs marques ; les cotes viennent d'un
  [THUSTAND](https://www.amazon.fr/dp/B09C255SW7). Pour une autre marque ou une autre
  caméra, comparer d'abord la tête avec [`releves.md`](releves.md) ;
- 7 vis M5 × 25 à tête cylindrique : une pour la patte, deux pour fixer le
  bras sur le poteau, quatre pour fixer le poteau sur le socle ;
- 7 écrous M5 ;
- sans cale, la vis d'origine de la patte (M5 × 12) suffit : sa tête descend
  de 4,5 mm dans le lamage de la patte ;
- du filament **gris mat** pour le socle, qui sert de fond aux photos.

## Impression

| Pièce | Fichier | Position | Supports |
|---|---|---|---|
| Bras | `stl/bras.stl` | à plat, plateau sur le plateau d'impression | aucun |
| Socle | `stl/socle.stl` | à plat, dessus vers le haut | aucun |
| Support V1c | `stl/support-v1c.stl` | à plat, dessous sur le plateau d'impression | aucun |
| Poteau | `stl/poteau.stl` | debout, semelle sur le plateau d'impression | aucun |
| Essai de la cuvette | `stl/gabarit-carte.stl` | à plat | aucun |
| Cales | `stl/cale-1.stl` à `stl/cale-5.stl` | à plat | aucun |

Les fentes des écrous et le tunnel de la batterie sont des ponts de moins de
9 mm, les plafonds des lamages sous le socle des ponts de 10 mm (lamages de
6 mm de profondeur pour des têtes de 5 mm). Le socle mesure environ 182 × 158 × 16 mm, le support V1c
104 × 127 × 13 mm, le poteau environ
55 × 44 × 120 mm.

## Montage

1. Glisser un écrou M5 dans chacune des quatre fentes du bas du poteau
   (ouvertes sur les côtés), puis emboîter la semelle dans l'empreinte du
   socle. La paroi de l'empreinte retient les écrous.
2. Sans retourner l'ensemble, faire dépasser l'arrière du socle du bord de la
   table d'environ 30 mm, puis visser les quatre vis M5 × 25 par le dessous.
   Couché sur un côté, l'ensemble laisserait les écrous glisser hors de l'axe
   des vis. Les têtes se logent dans les lamages : le socle reste à plat sur
   la table.
3. Glisser un écrou M5 dans chacune des deux fentes du haut du poteau
   (ouvertes vers l'arrière).
4. Poser le bras sur le poteau, plot au-dessus du poteau, et le fixer avec
   deux vis M5 × 25 par les deux trous lamés du plot.
5. Glisser un écrou M5 dans la fente au bout du plot.
6. Détacher la tête de caméra de son bras articulé. Poser la cale choisie
   dans l'empreinte (voir ci-dessous), puis la tête, objectif vers le bas,
   câble passé par l'ouverture du pont. Poser la rondelle de la cale sur le
   plot, sous la patte.
7. Visser la patte avec une vis M5 × 25, sans forcer : la tête doit
   rester à plat dans l'empreinte.
8. Poser le support de la carte dans le logement du socle, trou rond et
   boutonnière sur les deux pions. Il n'a pas besoin d'être fixé. Pour
   changer de type de carte, soulever le support et poser l'autre.
9. Poser la boussole et le niveau à bulle dans leurs creux, en bas du champ.
   Les creux sont aussi profonds que les objets (8 et 7 mm, estimés) : ils
   affleurent, et restent dans l'image à la hauteur nominale de 116 mm. Mesurer
   les objets à réception et corriger `reperes_hauteur` si besoin.

## Réglage de la hauteur

La potence est dessinée pour 113 mm entre la face vitrée de l'objectif et le
dessus du circuit, sans cale. La **cale de 3 mm** donne la hauteur nominale de
116 mm, celle du cadrage d'origine (objectif à 120 mm de la table, circuit de
la V1c posée à ~4 mm). Les autres cales corrigent dans les deux sens, de 114 à
118 mm. Chaque cale comporte une plaque au contour de la tête et
une rondelle pour la patte, de même épaisseur.

Pour un écart de plus de 2 mm, modifier `objectif_carte` ou `marge_cale` dans
`support_photo/parametres.py`, régénérer les fichiers et réimprimer **le poteau seul** :
le socle ne dépend pas de la hauteur. Il couvre le champ de la caméra jusqu'à
`objectif_carte = 126`, soit 10 mm de plus que la hauteur nominale ; au-delà,
une vérification demande d'agrandir le socle.

## Prise de vue

La caméra apparaît comme `/dev/video4` (MJPEG jusqu'à 3264 × 2448). Garder
l'exposition automatique et laisser 60 images de chauffe :

```bash
ffmpeg -f v4l2 -input_format mjpeg -video_size 3264x2448 -i /dev/video4 \
  -vf "select=gte(n\,60),hflip,vflip,format=yuvj420p" -frames:v 1 -y photo.jpg
```

Le grand côté de l'image suit la carte. Le bout arrondi de la carte apparaît
à droite. Depuis le 2026-11-30, la carte est posée dans l'autre sens qu'au
premier tirage (retournée à plat de 180°) pour que la pince SWD atteigne J8
du côté opposé au poteau : `hflip,vflip` remet l'image dans le sens des
captures précédentes. La poche de la batterie a suivi : elle est du côté du
connecteur micro:bit, d'où sort le fil.

## Flasher en SWD, carte posée

J8 (SWD de la puce d'interface DAPLink, un STM32F103 : bootloader et firmware DAPLink) est au bord de la carte, du côté opposé au poteau. La
pince pogo (pas de 1,27 mm) de la ST-Link se ferme sur ce bord : sa mâchoire
du bas passe dans la rainure du support V1c, et la pince dépasse du socle d'environ
20 mm. Un test (`test_pince_et_jacdac_dans_la_potence`) vérifie qu'une pince de
60,63 × 16,22 mm, fermée sur la carte, ne touche aucune pièce.

## Câble Jacdac

Les ergots Jacdac J5 et J6, de part et d'autre de l'écran, restent
accessibles : une rainure ouverte vers le haut loge le connecteur branché
(14,15 × 9,53 × 5,03 mm, avec 1 mm de jeu) sur 20 mm au-delà du bord de la
carte. Le câble se relève ensuite. Le même test le vérifie.

## Plans cotés et STEP

Un plan par pièce donne les cotes à vérifier au pied à coulisse sur un
tirage : logement de la tête, plot, cuvette, rainures, logement du support,
pions, repères, empreinte et semelle. Ce ne sont pas des plans de fabrication
complets.

- [`plans/bras.svg`](plans/bras.svg) : vue de dessus et coupe en long ;
- [`plans/socle.svg`](plans/socle.svg) : logement, pions, repères, empreinte du poteau, coupe dans l'axe optique ;
- [`plans/support.svg`](plans/support.svg) : support V1c, avec cuvette, rainures, trou rond et boutonnière, et coupe ;
- [`plans/poteau.svg`](plans/poteau.svg) : vue de côté, coupes du dessus et de la semelle.

Chaque pièce existe aussi en **STEP** (`step/*.step`), à la géométrie exacte, pour
l'ouvrir dans une CAO (FreeCAD, Onshape, Fusion…) ou la combiner avec un modèle de
la carte.

Les valeurs des cotes de chaque plan sont relevées dans `plans/<pièce>.cotes.json`.

## Modifier le modèle

Installation, export et tests sont communs à tous les objets : voir [`commun/README.md`](../commun/README.md).
Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter support-photo
```

| Fichier de `support_photo/` | Rôle |
|---|---|
| `parametres.py` | cotes de la potence, avec leur origine, et grandeurs dérivées |
| `support.py` | support V1c et essai de la cuvette |
| `socle.py`, `poteau.py` | socle commun, poteau |
| `tete.py`, `cale.py` | bras (empreinte de la tête), cales |
| `potence.py` | potence assemblée, champ de la caméra |
| `verifications.py` | vérifications communes à toutes les pièces |
| `plans.py`, `livrables.py` | plans cotés, liste des pièces à exporter |

Une variante se crée sans toucher au fichier, par exemple une cale de 3 mm :
`replace(PARAMS, cale_epaisseur=3)` (module `dataclasses`). Des vérifications
arrêtent la construction si une cote rend la pièce inutilisable : vis trop
courte, creux trop profond pour le support, support trop épais pour le socle,
socle plus petit que le champ, repère hors de l'image ou sur le logement, vis
trop près du magnétomètre, poteau ou semelle dans le champ, empreinte du poteau
sur la poche de batterie. Les tests vérifient en plus qu'**aucune partie de la
potence n'entre dans le champ de la caméra**.

## Essais des capteurs

Le programme [`ble/reference-xiaomi`](https://github.com/steamicc/micropython-steami-sample/tree/main/examples/ble/reference-xiaomi)
compare la température et l'humidité de la carte à celles d'un thermomètre Xiaomi posé à côté.
L'écran montre les deux mesures : une photo prise sous la potence suffit pour contrôler les capteurs.
La [page du wiki](https://wiki.steami.cc/docs/software/micropython/explorer/radio/programmes/reference)
explique comment le lancer.
