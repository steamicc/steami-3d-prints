# steami-3d-prints

Des accessoires à imprimer en 3D pour la carte [STeaMi](https://www.steami.cc/) V1c : la
photographier, ranger plusieurs cartes, fixer des modules Jacdac (petits
modules électroniques reliés par câble) pour un montage.

Les fichiers à imprimer (STL) sont dans [`support-photo/stl/`](support-photo/stl/). Le
[README de `support-photo/`](support-photo/README.md) explique comment imprimer chaque pièce et
comment monter la potence.

## Les objets

| Objet | À quoi il sert | Pour qui | État |
|---|---|---|---|
| [Potence photo](support-photo/README.md#principe) | Tenir une caméra au-dessus de la carte, toujours à la même place | Bancs d'essai, enseignants qui montrent la carte à l'écran ; caméra KB-700 (voir sous le tableau) | Utilisée sur notre banc, [contrôles à terminer](https://github.com/steamicc/steami-3d-prints/issues/2) |
| [Plateau de carte](support-photo/README.md#plateau-de-carte) | Ranger les cartes, une par plateau, en pile | Tous les utilisateurs de la carte | Pas encore essayé en entier : seul un morceau, côté connecteur Jacdac, a été vérifié avec la carte |
| [Plateau Jacdac](support-photo/README.md#plateau-jacdac) | Fixer des modules Jacdac sur une table percée, avec des picots | Tous les utilisateurs de modules Jacdac | Table imprimée ; nouveaux picots et potelets à essayer |

Les deux plateaux s'utilisent seuls. Ils se posent aussi sur le socle (la base) de la potence.

La potence est dessinée pour la tête du visualiseur KB-700 (corps d'environ 100 × 50 × 17 mm). Ce
modèle générique est vendu sous plusieurs marques : le nôtre est un
[THUSTAND](https://www.amazon.fr/dp/B09C255SW7), et le
[Gawervan](https://www.amazon.fr/dp/B0DB5RS24P) paraît identique sur les photos. Avant d'imprimer,
mesurer la tête et comparer avec [`releves.md`](support-photo/releves.md) ; si elle diffère, il faut
modifier le modèle.

![Deux potelets plantés sur le plateau Jacdac, câble enroulé autour](support-photo/images/potelets.webp)

*Illustration : les câbles Jacdac s'enroulent sur deux potelets plantés dans la table (pas encore
essayés).*

## Modifier les pièces

Les pièces sont décrites en Python avec [build123d](https://build123d.readthedocs.io/). Les STL,
les STEP et les plans cotés sont produits à partir de ce modèle, et des tests automatiques
vérifient qu'ils sont à jour : voir [Modifier le modèle](support-photo/README.md#modifier-le-modèle). Les conceptions sont
dans [`docs/superpowers/`](docs/superpowers/).

Une question, un défaut d'impression, une idée d'accessoire :
[ouvrir une issue](https://github.com/steamicc/steami-3d-prints/issues).

## Origine

Ces pièces viennent du dépôt [steami-tools](https://github.com/steamicc/steami-tools), avec leur
historique. Les numéros d'issues et de PR des anciens commits y renvoient.

## Licence

Ce dépôt est publié sous licence publique générale GNU, version 3 ou ultérieure
(`GPL-3.0-or-later`) : voir [`LICENSE`](LICENSE).

Exception : le contour de la carte, `support-photo/donnees/STeaMi.GKO`, garde sa licence
[BSD 2-Clause](support-photo/donnees/LICENCE-reference-design.txt).

## Financement

Le développement de ce projet a été financé dans le cadre du projet I-NOVMICRO #2.

> Opération soutenue par l'État dans le cadre de l'AMI Compétences et Métiers d'Avenir du Programme France 2030, opéré par la Caisse des Dépôts, avec le soutien de la Région Sud.

<p>
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/france-2030.png" alt="France 2030" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/banque-des-territoires-caisse-des-depots.png" alt="Banque des Territoires – Caisse des Dépôts" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/region-sud.png" alt="Région Sud" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/campus-excellence-industrie-du-futur.png" alt="Campus d'excellence Industrie du Futur Sud" height="80">
</p>
