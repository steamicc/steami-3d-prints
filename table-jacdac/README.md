# Table Jacdac

Une table percée sur laquelle se fixent des modules
[Jacdac](https://jacdac.github.io/jacdac-docs/), pour préparer un montage et le garder en
place. Elle a le format des [plateaux de rangement](../rangement-cartes/README.md).

**État au 2026-12-30** : la table est imprimée et des modules s'y posent bien. Les premiers
picots, pleins, entraient mal et cassaient ; les picots à tige fendue qui les remplacent
sont imprimés et conviennent. Les potelets n'ont **pas encore été essayés**.

## Pièces à imprimer

| Pièce | Fichier | Position | Quantité |
|---|---|---|---|
| Table | `stl/table-jacdac.stl` | table sur le plateau d'impression, jupe vers le haut | 1 par kit |
| Picot | `stl/picot.stl` | couché, sur son méplat | 2 par module |
| Potelet | `stl/potelet.stl` | couché, sur son méplat | 2 pour les câbles |
| Éprouvette des trous | `stl/eprouvette-trous.stl` | à plat, pion vers le haut | 1 (2 pour essayer aussi les pions des plateaux) |

Aucune pièce ne demande de supports. Les picots et les potelets s'impriment
couchés, sur un méplat : les couches suivent leur longueur, et ils ne cassent
plus à la jonction de deux couches comme debout. Leur tige est fendue : au
repos, elle dépasse le trou de 0,1 mm par côté (`serrage_tige`), et ses deux
moitiés se resserrent à l'enfoncement.

Chaque pièce existe aussi en STEP (`step/`), et les cotes à vérifier sur un tirage sont sur
le plan [`plans/table-jacdac.svg`](plans/table-jacdac.svg).

## Utilisation

La table est percée tous les 10 mm, le pas des trous de fixation des modules au
format [EC30](https://github.com/jacdac/jacdac-docs/blob/main/src/pages/ddk/design/ec30.mdx).
Enfoncer deux picots par module, en diagonale, puis poser le module dessus.
Laisser libres les trous dans l'axe des connecteurs.

- **Ne jamais mettre de vis ni de pièce métallique dans les trous des
  modules** : ils portent les signaux et l'alimentation du bus.
- Elle s'empile sur les [plateaux de cartes](../rangement-cartes/README.md), **en haut** : rien ne se
  pose au-dessus.
- Sur le socle de la [potence photo](../support-photo/README.md), elle prend la place du support
  de la carte. La carte STeaMi reste à côté, reliée par le câble Jacdac.
- Un kit A de KittenBot tient sur les dix premières rangées. Les deux dernières
  servent aux câbles, enroulés sur les potelets.

Pour ranger un câble Jacdac sur la table, planter deux potelets dans les
dernières rangées, comme des picots, et enrouler le câble autour des deux. La
tête retient les spires.

![Deux potelets plantés dans l'avant-dernière rangée, câble enroulé autour, et vue de côté d'un potelet](images/potelets.webp)

L'image se régénère avec `outils/illustration_potelets.py` : la table et
les potelets viennent des STL, le câble est dessiné.

## Ordre des essais

1. Imprimer une éprouvette des trous et quelques picots. Enfoncer un picot dans
   chaque trou **par la face qui était sur le plateau d'impression**, comme sur la
   table, imprimée à l'envers (1 à 5 encoches : 0 ; 0,05 ; 0,1 ; 0,15 ; 0,2 mm de jeu
   par côté). Il doit s'enfoncer à la main dans le trou 3, celui de la table, et y
   tenir quand on retourne l'éprouvette. S'il force, réduire `serrage_tige` ; s'il
   tombe, l'augmenter.
2. Imprimer la table, puis la série de picots.

Le trou 3 (`jeu_tige`, 0,1 mm) vient du premier essai, le 2026-12-22. Après un changement
de `serrage_tige` ou de `jeu_tige` (`ParamsEC30`, dans `commun/parametres.py`), **régénérer les fichiers
avant d'imprimer**.

## Modifier le modèle

Les cotes de la table sont dans `table_jacdac/parametres.py` ; celles des trous, des picots et des
potelets, partagées avec l'[établi](../etabli-jacdac/README.md), dans `commun/parametres.py`
(`ParamsEC30`), avec leur origine dans [`releves.md`](releves.md). Les formes sont dans
`table_jacdac/table.py` et `commun/ec30.py`. Installation et
tests : [`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter table-jacdac
```
