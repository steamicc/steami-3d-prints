# Socle de mesure et écran anti-lueur

Un socle pour laisser une carte STeaMi V1c mesurer pendant des heures ou des jours : le bruit
d'une salle, le confort d'une pièce, une chambre pendant la nuit. La carte reste à plat, écran
vers le haut, avec de l'air dessous, et son câble USB est retenu par le socle.

Pour la nuit, un panneau sombre s'enfiche à gauche ou à droite. Il cache au dormeur l'écran, qui
garde une lueur même sur une page noire, et les LED de la carte.

**État au 2026-12-26** : prototype, pas encore imprimé.

![Le socle seul, avec la carte, puis avec le panneau](images/socle-mesure.svg)

## Imprimer

| Pièce | Fichier | Position | Supports |
|---|---|---|---|
| Socle | `stl/socle.stl` | à l'endroit | aucun |
| Écran anti-lueur | `stl/ecran-anti-lueur.stl` | à plat | aucun |

Couches de 0,2 mm, en PETG de préférence. Compter environ 1 h et 25 g pour le socle,
45 min et 31 g pour l'écran (estimations de Bambu Studio pour une H2C).
Chaque pièce tient sur un plateau de 180 × 180 mm, en deux impressions.

Imprimer l'écran dans une matière **noire et opaque** : un plastique clair laisserait passer la
lumière. Pour le socle, éviter les filaments chargés en métal ou en carbone : il touche des
contacts de la carte.

## Installer la carte

1. Glisser le bout micro:bit sous les deux becs, puis abaisser l'autre bout entre les butées.
   Rien ne doit forcer.
2. Brancher le câble USB. Le poser sur le plot arrière, puis le fixer avec une bande scratch
   passée dans le tunnel. Laisser une petite boucle entre la fiche et le plot.
3. La nuit, brancher d'abord le module Jacdac s'il y en a un, puis enfoncer le panneau dans les
   deux fentes du côté du lit. Le câble Jacdac passe dans l'encoche ; branché de l'autre côté,
   il est entièrement libre.

Pour retirer la carte : ouvrir la bande scratch, débrancher, soulever le bout USB, puis reculer.
Le bouton Reset est dessous : pour effacer un fichier avec B et Reset, sortir la carte du socle.

## Précautions

- Le socle est léger. Sur une étagère, le fixer avec un adhésif repositionnable, et ne pas
  laisser pendre le câble.
- Ne rien poser dessus et ne pas le couvrir : la carte chauffe un peu.
- Ne pas l'utiliser dans un lit, ni avec une batterie : rien n'est prévu pour la tenir.
- Régler la température du programme (`ECART_C`) **avec le socle**, et avec le panneau s'il sert.
- Le panneau peut modifier le son reçu par le micro : ne comparer que des relevés faits avec le
  même montage.
- Il ne cache la lueur que d'un côté. Le plafond et le reste de la pièce la reçoivent toujours.

## Essayer

- [ ] La carte entre et sort sans forcer, et ne bouge pas quand on appuie sur A et B.
- [ ] Câble fixé, la fiche USB ne force pas. Une petite traction sur le câble ne la débranche pas.
- [ ] Le panneau entre des deux côtés et tient droit ; le socle ne bascule pas quand on
  l'effleure.
- [ ] Dans le noir, depuis l'oreiller, ni l'écran ni les LED ne se voient.
- [ ] Après une heure, la température affichée est stable ; noter l'écart avec et sans socle.

Noter ce qui ne va pas dans [l'issue](https://github.com/steamicc/steami-3d-prints/issues/21). Les
cotes à vérifier sur un tirage sont sur les plans [`plans/socle.svg`](plans/socle.svg) et
[`plans/ecran-anti-lueur.svg`](plans/ecran-anti-lueur.svg).

## Modifier le modèle

Les cotes sont dans `socle_mesure/parametres.py`. Selon le résultat de l'essai :

| Défaut | Paramètre à changer |
|---|---|
| Le panneau force ou penche | `jeu_panneau` |
| La fiche USB est trop près du plot | `attache_distance` |
| Le câble tire la fiche vers le haut ou le bas | `attache_dessus` |
| Le socle bascule avec le panneau | `pieds_x` |

Installation et tests : [`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter socle-mesure
~/venvs/build123d/bin/python socle-mesure/outils/illustration.py
```
