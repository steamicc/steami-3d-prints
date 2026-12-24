# Boîtier de protection

Un boîtier pour porter une STeaMi V1c avec sa batterie : en badge autour du cou, ou au bras pour
mesurer un effort sportif. L'écran, l'USB, les connecteurs Jacdac et les boutons resteront
accessibles.

**État au 2026-12-24** : seule l'**éprouvette** existe, un morceau à imprimer pour essayer les
boutons. Elle n'a pas encore été imprimée. Le boîtier complet sera dessiné après cet essai :
[suivi](https://github.com/steamicc/steami-3d-prints/issues/7).

![L'éprouvette et ses quatre capuchons, vus de face puis de l'arrière](images/eprouvette.svg)

## Imprimer l'éprouvette

| Pièce | Fichier | Nombre | Position |
|---|---|---|---|
| Bas de la façade | `stl/eprouvette-facade.stl` | 1 | face avant contre le plateau |
| Croix | `stl/croix.stl` | 1 | flèches vers le haut |
| Croix de rechange, au trou un peu plus large | `stl/croix-large.stl` | 1 | flèches vers le haut |
| Capuchon de Menu | `stl/capuchon-menu.stl` | 1 | face avant contre le plateau |
| Capuchon de A et de B | `stl/capuchon-ab.stl` | **2** | face avant contre le plateau |

Les fichiers sont déjà dans la bonne position. Aucun support. Couches de 0,2 mm au plus, en PETG
de préférence : c'est la matière prévue pour le boîtier. Les capuchons sont petits : une bordure
(brim) les aide à tenir au plateau ; la retirer soigneusement, sinon ils frottent.

## Monter

Il faut deux élastiques. Carte éteinte : USB et batterie débranchés.

Avant de monter, présenter la croix sur le manche de la carte : elle doit descendre sans forcer.
Si elle n'entre pas, prendre la croix de rechange.

1. Poser deux livres de même épaisseur côte à côte, écartés de 4,5 cm. Poser la façade dessus,
   face avant vers le bas, un livre sous son bord gauche et un sous son bord droit : les
   capuchons dépasseront dans le vide.
2. Glisser les capuchons par l'arrière. La croix a ses flèches vers l'avant ; A et B sont
   identiques.
3. Poser la carte dessus, écran vers le bas, les deux pions dans les trous extérieurs du
   connecteur micro:bit. Garder un doigt dessus, près du connecteur : la carte bascule du côté de
   l'écran. De l'autre main, guider la croix par-dessous jusqu'à ce que le manche entre dans son
   trou carré.
4. Sans lâcher la carte, passer un élastique dans chaque paire de gorges, autour de la façade et
   de la carte, puis retourner l'ensemble.

Si la carte ne descend pas jusqu'aux quatre appuis, ne pas forcer : un capuchon est de travers.

## Essayer

L'élastique du haut cache en partie les LED : c'est normal, le boîtier complet n'en aura pas. La
croix a plus de jeu en hauteur que les autres capuchons, et peut cliqueter quand on secoue.

Rebrancher l'USB. Le programme [Compter les tapes](https://wiki.steami.cc/docs/software/micropython/explorer/led-boutons/boutons/compter)
affiche le nombre d'appuis sur chaque bouton.

- [ ] Les capuchons bougent librement et ne sortent pas quand on retourne l'ensemble.
- [ ] Sans rien toucher, aucun appui n'est compté, même en secouant.
- [ ] Cent appuis sur chaque bouton : aucun ne reste enfoncé.
- [ ] Chaque flèche de la croix compte seule, sans sa voisine.
- [ ] A ne déclenche pas B, ni l'inverse, même en appuyant au bout du capuchon.
- [ ] Les appuis sont agréables, avec un doigt d'adulte et un doigt d'enfant.

Noter ce qui ne va pas, avec le bouton concerné, dans
[l'issue du boîtier](https://github.com/steamicc/steami-3d-prints/issues/7). Les cotes à vérifier
sur un tirage sont sur le plan [`plans/eprouvette-facade.svg`](plans/eprouvette-facade.svg).

## Modifier le modèle

Les cotes du boîtier sont dans `boitier/parametres.py` ; celles de la carte, avec leur origine,
dans [`commun/releves.md`](../commun/releves.md). Selon le résultat de l'essai :

| Défaut | Paramètre à changer |
|---|---|
| Un capuchon rond ou oblong frotte | `bouton_jeu` |
| La croix frotte sur la façade | `croix_jeu` |
| Les deux croix sont trop serrées ou trop lâches sur le manche | `croix_jeu_manche`, `croix_jeu_manche_large` |
| Un bouton reste enfoncé | `bouton_garde`, à augmenter |
| Les capuchons dépassent trop ou pas assez | `depassement` |

Installation et tests : [`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter boitier
~/venvs/build123d/bin/python boitier/outils/illustration.py
```
