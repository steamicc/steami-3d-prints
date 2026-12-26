# Support du Magnet Sensor

Tenir le module Jacdac **Magnet Sensor** de KittenBot à la bonne distance d'un aimant, pour compter
les passages d'un pendule, les tours d'une éolienne ou ceux d'un anémomètre. Trop loin, des
passages manquent, parfois sans que rien ne le signale.

**État au 2026-12-26** : seule l'**éprouvette** existe, pas encore imprimée. Elle sert à mesurer
jusqu'où le module voit l'aimant, et à essayer un réglage par fentes, sans aucun métal. Le support
sera dessiné d'après ces mesures. Les cotes du module viennent du catalogue Jacdac et n'ont pas
été vérifiées sur un vrai module.

![L'éprouvette montée : le module debout sur une base à fentes numérotées, l'aimant collé derrière une plaque](images/eprouvette.svg)

## Imprimer l'éprouvette

| Pièce | Fichier | Position | Quantité |
|---|---|---|---|
| Base | `stl/eprouvette-base.stl` | à l'endroit, chiffres vers le haut | 1 |
| Porte-module | `stl/eprouvette-porte-module.stl` | à plat | 1 |
| Porte-aimant | `stl/eprouvette-porte-aimant.stl` | à plat, croix vers le haut | 1 |
| Picot | [`picot.stl` de la table Jacdac](../table-jacdac/stl/picot.stl) | couché | 4 |

Les fichiers sont déjà dans la bonne position, sans supports. Couches de 0,2 mm, en PETG de
préférence. Compter environ 1 h et 32 g pour la base, 15 min et 4 g pour chaque plaque (estimations
de Bambu Studio pour une H2C).

**Aucun métal** : ni vis, ni filament chargé en métal. Les trous du module portent ses signaux et son
alimentation, et le fer fausserait la mesure.

## Mesurer la distance de détection

> Un petit aimant puissant n'est pas un jouet : en avaler est dangereux, surtout plusieurs. Le tenir
> loin des stimulateurs cardiaques et des jeunes enfants.

1. Enfoncer les quatre picots dans le porte-module, par la face aux trous évasés. Poser le module
   dessus, composants vers l'extérieur, puis brancher son câble sur la carte.
2. Glisser le porte-module dans la fente **A**, module tourné vers les chiffres.
3. Coller l'aimant à plat au centre de la croix, avec de l'adhésif, puis glisser le porte-aimant
   dans la fente **60**, croix et aimant du côté **opposé** au module. L'aimant agit à travers le
   plastique.
4. Écarter les objets en fer ou en acier, et poser la carte aussi loin que le câble le permet.
5. Lancer [le programme du capteur d'aimant](https://python.steami.cc/?exemple=communication/jacdac-aimant).
   Il affiche la force du champ, en pourcentage ; sous 12 % environ, il écrit 0.
6. Avancer le porte-aimant de fente en fente. Noter la force à chaque fois, et la première fente où
   `Aimant !` s'affiche. Recommencer en reculant : le module peut perdre l'aimant plus loin qu'il ne
   l'a trouvé.
7. Décoller l'aimant, le **retourner**, et refaire les mesures.

Les chiffres donnent la distance, en millimètres, entre le **circuit du module** et la **face de
l'aimant** qui le regarde. Un petit trait sans chiffre
marque les 5 mm intermédiaires. Avec le module dans la fente **b**, ajouter **7,5 mm** : les deux
fentes ensemble donnent une mesure tous les 2,5 mm, à partir de 10 mm.

À noter dans [l'issue](https://github.com/steamicc/steami-3d-prints/issues/35) :

| Aimant (diamètre × épaisseur) | Sens | `Aimant !` apparaît à | L'aimant est perdu à | Force à 10 mm | Force à 20 mm |
|---|---|---|---|---|---|
| | 1 | | | | |
| | retourné | | | | |

Un aimant qui passe vite peut demander une distance plus courte : ce sera
[l'essai suivant](https://github.com/steamicc/steami-3d-prints/issues/37).

## Essayer les fentes

- [ ] Les plaques entrent et sortent à la main, et tiennent droites.
- [ ] Le module descend sur ses picots sans forcer et n'en glisse pas.

Si une plaque force ou penche, changer `jeu_fente` dans `support_aimant/parametres.py`. Les cotes à
vérifier sur un tirage sont sur les plans [de la base](plans/eprouvette-base.svg) et
[du porte-module](plans/eprouvette-porte-module.svg).

## Modifier le modèle

Les cotes sont dans `support_aimant/parametres.py` ; celles des picots et de leurs trous, partagées
avec la [table Jacdac](../table-jacdac/README.md), dans `commun/parametres.py`. Installation et tests :
[`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter support-aimant
~/venvs/build123d/bin/python support-aimant/outils/illustration.py
```
