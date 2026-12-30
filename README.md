# steami-3d-prints

Des accessoires à imprimer en 3D pour la carte [STeaMi](https://www.steami.cc/) V1c : la
photographier, la porter sur soi, la poser pour une longue mesure, la tenir debout, tenir son écran,
ranger plusieurs cartes, fixer des modules Jacdac (petits modules électroniques reliés par câble)
pour un montage ou une mesure.

Chaque objet a son dossier : un README qui explique comment l'imprimer et l'utiliser, et les
fichiers à imprimer dans `stl/`.

## Les objets

| Objet | À quoi il sert | Pour qui | État |
|---|---|---|---|
| [Potence photo](support-photo/README.md) | Tenir une caméra au-dessus de la carte, toujours à la même place | Bancs d'essai, enseignants qui montrent la carte à l'écran ; caméra KB-700 (voir sous le tableau) | Utilisée sur notre banc, [contrôles à terminer](https://github.com/steamicc/steami-3d-prints/issues/2) |
| [Rangement des cartes](rangement-cartes/README.md) | Ranger les cartes, une par plateau, en pile | Tous les utilisateurs de la carte | Pas encore essayé en entier : seul un morceau, côté connecteur Jacdac, a été vérifié avec la carte |
| [Table Jacdac](table-jacdac/README.md) | Fixer des modules Jacdac sur une table percée, avec des picots | Tous les utilisateurs de modules Jacdac | Table et picots imprimés, ils conviennent ; potelets à essayer |
| [Établi Jacdac](etabli-jacdac/README.md) | Préparer un grand montage Jacdac et ranger les modules dans des tiroirs | Montages d'une dizaine de modules | En cours : un bloc miniature à imprimer pour essayer le tiroir et l'assemblage |
| [Support de l'écran](support-ecran/README.md) | Tenir l'écran rond au-dessus du circuit | Remplacer un support cassé, sur une V1c | Forme reprise de la pièce d'origine ; tirage à partir de ce dépôt pas encore essayé |
| [Socle de mesure](socle-mesure/README.md) | Poser la carte à plat pour une longue mesure, et cacher sa lueur la nuit | Relevés de plusieurs heures : bruit, confort d'une pièce, chambre la nuit | Prototype à imprimer et à essayer |
| [Support du Light Sensor](support-lumiere/README.md) | Tenir le capteur de lumière Jacdac à plat, ou face à la pièce | Mesures de lumière : ensoleillement, éclairage d'un lieu, chambre la nuit | Prototype à imprimer et à essayer |
| [Support du Magnet Sensor](support-aimant/README.md) | Tenir le capteur d'aimant Jacdac à la bonne distance d'un aimant | Pendule, éolienne, anémomètre | En cours : une éprouvette à imprimer pour mesurer la distance de détection |
| [Support debout](support-debout/README.md) | Tenir la carte debout, capteur de distance vers l'avant | Mesures de distance : chariot, plan incliné | Prototype à imprimer et à essayer |
| [Boîtier de protection](boitier/README.md) | Porter la carte et sa batterie, autour du cou ou au bras | Mesures personnelles, activités radio, sport | En cours : un morceau à imprimer pour essayer les boutons |

Chaque objet s'utilise seul. Les plateaux de rangement et la table Jacdac ont le même format : ils
s'empilent, et se posent aussi sur le socle (la base) de la potence.

La potence est dessinée pour la tête du visualiseur KB-700 (corps d'environ 100 × 50 × 17 mm). Ce
modèle générique est vendu sous plusieurs marques : le nôtre est un
[THUSTAND](https://www.amazon.fr/dp/B09C255SW7), et le
[Gawervan](https://www.amazon.fr/dp/B0DB5RS24P) paraît identique sur les photos. Avant d'imprimer,
mesurer la tête et comparer avec [`releves.md`](support-photo/releves.md) ; si elle diffère, il faut
modifier le modèle.

![Deux potelets plantés sur la table Jacdac, câble enroulé autour](table-jacdac/images/potelets.webp)

*Illustration : les câbles Jacdac s'enroulent sur deux potelets plantés dans la table (pas encore
essayés).*

## Modifier les pièces

Les pièces sont décrites en Python avec [build123d](https://build123d.readthedocs.io/). Les STL,
les STEP et les plans cotés sont produits à partir de ce modèle, et des tests automatiques
vérifient qu'ils sont à jour : voir [`commun/`](commun/README.md), qui contient ce que les objets partagent et explique comment
en ajouter un.

Une question, un défaut d'impression, une idée d'accessoire :
[ouvrir une issue](https://github.com/steamicc/steami-3d-prints/issues).

## Origine

Ces pièces viennent du dépôt [steami-tools](https://github.com/steamicc/steami-tools), avec leur
historique. Les numéros d'issues et de PR des anciens commits y renvoient.

## Licence

Ce dépôt est publié sous licence publique générale GNU, version 3 ou ultérieure
(`GPL-3.0-or-later`) : voir [`LICENSE`](LICENSE).

Exception : le contour de la carte, `commun/donnees/STeaMi.GKO`, garde sa licence
[BSD 2-Clause](commun/donnees/LICENCE-reference-design.txt).

## Financement

Le développement de ce projet a été financé dans le cadre du projet I-NOVMICRO #2.

> Opération soutenue par l'État dans le cadre de l'AMI Compétences et Métiers d'Avenir du Programme France 2030, opéré par la Caisse des Dépôts, avec le soutien de la Région Sud.

<p>
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/france-2030.png" alt="France 2030" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/banque-des-territoires-caisse-des-depots.png" alt="Banque des Territoires – Caisse des Dépôts" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/region-sud.png" alt="Région Sud" height="80">
  <img src="https://raw.githubusercontent.com/steamicc/assets/main/financeurs/campus-excellence-industrie-du-futur.png" alt="Campus d'excellence Industrie du Futur Sud" height="80">
</p>
