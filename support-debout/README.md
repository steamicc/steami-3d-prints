# Support debout

Un support qui tient une carte STeaMi V1c **debout**, écran et capteur de distance vers l'avant,
pour les expériences où toutes les distances se comptent à partir de la carte : un chariot qui
roule, une descente sur une planche inclinée.

Le bout micro:bit glisse dans deux rainures. La plaque derrière les boutons sert d'appui aux
doigts : on **pince** le bouton au lieu de pousser la carte.

**État au 2026-12-26** : prototype, pas encore imprimé.

![Le support seul, la carte en place, puis la vue de derrière](images/support-debout.svg)

## Imprimer

| Pièce | Fichier | Position | Supports |
|---|---|---|---|
| Support | `stl/support.stl` | base sur le plateau | aucun |

Couches de 0,2 mm, en PETG de préférence. Compter environ 1 h 10 et 31 g (estimation de Bambu
Studio pour une H2C).

Éviter les filaments chargés en métal ou en carbone, et ne pas ajouter de vis : le bout micro:bit
porte des contacts électriques.

## Installer la carte

1. Coller la base avec de l'adhésif, au moins devant et derrière. Elle est légère : sans adhésif,
   elle peut basculer. Sur une planche inclinée, la planche doit faire au moins 90 mm de large.
2. Glisser la carte par le haut, bout micro:bit en bas, écran du côté des traits gravés, jusqu'au
   fond. Rien ne doit forcer.
3. Brancher le câble USB, le faire redescendre derrière et le fixer avec une bande scratch (12 mm
   au plus) passée sous le petit pont. Laisser une boucle lâche, pour qu'il ne tire pas sur la carte.

Pour appuyer sur A ou B : le pouce sur le bouton, l'index derrière la plaque. Retirer ensuite la main
**par derrière**.

Pour retirer la carte, tenir la base et tirer la carte vers le haut.

## Mesurer une distance

- Le trait gravé **en travers**, visible aussi sur les côtés, est dans le plan du capteur de
  distance : y placer le zéro du mètre ruban.
- Le trait gravé **devant** est dans l'axe du capteur, qui se trouve à droite de l'écran : placer le
  milieu du chariot en face.
- Ne rien poser devant la carte. Le champ du capteur s'élargit avec la distance ; il touche la table
  vers 30 cm (calcul). Si les mesures sont fausses plus loin, poser le support sur une boîte.

## Essayer

- [ ] La carte entre et sort sans forcer, et ne penche pas.
- [ ] Chariot immobile, la distance affichée ne change pas quand on pince A puis B.
- [ ] La croix, le câble USB et les deux prises Jacdac s'utilisent sans gêne.
- [ ] Le support collé reste en place sur une table, puis sur une planche (cale de 3 cm sous 80 cm).
- [ ] Un carton à 20 cm du trait donne environ 200 mm. Refaire à 50 cm et à 1 m.

Noter ce qui ne va pas dans [l'issue](https://github.com/steamicc/steami-3d-prints/issues/39).
Points déjà connus : [jeu dans les rainures](https://github.com/steamicc/steami-3d-prints/issues/40), [tenue de la base](https://github.com/steamicc/steami-3d-prints/issues/41),
[rehausse et Solar Sensor](https://github.com/steamicc/steami-3d-prints/issues/42). Les cotes à vérifier sur un tirage sont sur le plan
[`plans/support.svg`](plans/support.svg).

## Modifier le modèle

Les cotes sont dans `support_debout/parametres.py`.

| Défaut | Paramètre à changer |
|---|---|
| La carte force ou penche | `jeu_rainure` |
| Les lèvres devant la carte cassent | `levre` |
| Le support bascule | `base` |

Installation et tests : [`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter support-debout
~/venvs/build123d/bin/python support-debout/outils/illustration.py
```
