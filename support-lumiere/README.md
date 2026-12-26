# Support du Light Sensor

Un petit pont qui tient le module Jacdac **Light Sensor** de KittenBot, relié à la carte STeaMi par
son câble. Il se pose de deux façons :

- **à plat**, capteur vers le haut : ensoleillement d'une journée, éclairage de plusieurs lieux ;
- **basculé sur sa paroi inclinée**, face à la pièce : lumière d'une chambre pendant la nuit.

Le capteur garde ainsi la même hauteur et la même orientation d'une mesure à l'autre, loin de la
lueur de l'écran.

**État au 2026-12-26** : prototype, pas encore imprimé. Les cotes du module viennent du catalogue
Jacdac et n'ont pas été vérifiées sur un vrai module.

![Le support à plat, à plat sous une feuille blanche, puis incliné face à la pièce](images/support-lumiere.svg)

## Imprimer

| Pièce | Fichier | Position | Supports | Quantité |
|---|---|---|---|---|
| Support | `stl/support.stl` | face percée sur le plateau | aucun | 1 |
| Picot | [`picot.stl` de la table Jacdac](../table-jacdac/stl/picot.stl) | couché | aucun | 4, ou 8 avec la feuille blanche |

Couches de 0,2 mm, en PETG de préférence. Compter environ 1 h 10 et 24 g pour le support
(estimation de Bambu Studio pour une H2C). Choisir une matière opaque et mate.

**Picots en plastique seulement** : les trous du module portent ses signaux et son alimentation.
Ni vis, ni filament chargé en métal ou en carbone.

## Installer le module

1. Enfoncer quatre picots dans les trous du centre, puis poser le module dessus, composants vers
   l'extérieur. Rien ne doit forcer.
2. Brancher le câble Jacdac d'un côté ou de l'autre.
3. Passer une bande scratch étroite (12 mm au plus) dans la fente et la refermer autour du câble et
   du bord. Laisser le câble un peu lâche entre la fiche et la bande.

**À plat**, tourner le support pour que le câble ne parte pas vers le Soleil. Fixer les pieds avec
un adhésif repositionnable.

**Sous une feuille blanche**, si le soleil éblouit le module : enfoncer quatre autres picots dans les
trous extérieurs, y poser un carré de papier de 5 cm et le tenir avec un peu d'adhésif. Garder la même
feuille pour toutes les mesures à comparer.

**Face à la pièce**, basculer le support sur sa paroi inclinée. La face se redresse, penchée de 15°
en arrière, et le module repose sur ses picots.

## Essayer

- [ ] Le module descend sur les picots sans forcer, et y reste quand le support est incliné.
- [ ] À plat, le support ne boite pas ; un niveau posé sur la face indique moins de 1°.
- [ ] Une petite traction sur le câble ne débranche pas le module et ne déplace pas le support.
- [ ] La feuille reste plane et ne touche pas le petit composant clair du centre, qui mesure la
  lumière.

Noter ce qui ne va pas dans [l'issue](https://github.com/steamicc/steami-3d-prints/issues/30). Les
cotes à vérifier sur un tirage sont sur le plan [`plans/support.svg`](plans/support.svg).

## Modifier le modèle

Les cotes sont dans `support_lumiere/parametres.py` ; celles des picots et de leurs trous, partagées
avec la [table Jacdac](../table-jacdac/README.md), dans `commun/parametres.py`.

| Défaut | Paramètre à changer |
|---|---|
| Le module glisse quand le support est incliné | `inclinaison` |
| Le support bascule ou se trouve trop haut | `hauteur` |
| La bande scratch ne passe pas | `fente`, `bande` |

Installation et tests : [`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter support-lumiere
~/venvs/build123d/bin/python support-lumiere/outils/illustration.py
```
