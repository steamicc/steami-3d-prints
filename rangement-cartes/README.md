# Rangement des cartes STeaMi

Un plateau ouvert par carte, à empiler sur un bureau ou dans une armoire. Le plateau
va aussi tel quel sur le socle de la [potence photo](../support-photo/README.md), à la
place du support V1c.

**État au 2026-12-24** : l'éprouvette a été essayée, la carte V1c, le connecteur Jacdac et
le câble y trouvent leur place. Le plateau entier et la pile **n'ont pas encore été
essayés**, et le plateau a été allégé depuis l'éprouvette : imprimer d'abord un plateau, puis deux, avant de lancer une série.

## Pièces à imprimer

| Pièce | Fichier | Position | Quantité |
|---|---|---|---|
| Plateau de carte | `stl/plateau-carte.stl` | à plat, pions vers le haut | 1 par carte |
| Éprouvette Jacdac | `stl/eprouvette-jacdac.stl` | à plat | 1, facultative |

Réglages conseillés, en PETG avec une buse de 0,4 mm :

- couches de 0,2 mm et **2 parois** : les parois du plateau font 1,7 mm, soit quatre lignes, sans remplissage ;
- **supports désactivés** : en automatique, le slicer en met dans les trous des pions et sous des ponts courts,
  où ils ne servent à rien et s'enlèvent mal ;
- profil « Standard » plutôt que « High Quality » : environ 50 min au lieu de 1 h 15, pour 24 g (estimation de
  Bambu Studio pour une H2C).

Un plateau mesure 104 × 127 mm, et
13 mm de haut sans les pions. Chaque pièce existe aussi en STEP (`step/`), et les cotes à vérifier sur
un tirage sont sur le plan [`plans/plateau-carte.svg`](plans/plateau-carte.svg).

## Utilisation

La carte V1c y reste en permanence, simplement posée : porter le plateau à peu
près à plat. Les plateaux s'empilent tous dans le même sens, au pas de 13 mm.
Pour sortir une carte, la pousser par-dessous. Le dessous est ouvert, et les composants d'une carte se logent dans le plateau
du dessus.

- Le câble USB-C et un câble Jacdac sur J5 peuvent rester branchés dans la
  pile. Pour en brancher un, sortir d'abord le plateau.
- J6 et la pince SWD ne sont pas accessibles : utiliser le
  support V1c de la [potence photo](../support-photo/README.md).
- Réservé à la V1c : le rebord ne laisse que la place de J3 et J4, pas celle des
  connecteurs Grove de la V1b.
- La batterie se range à part. Sur le banc, son fil passe toujours vers la
  poche du socle.
- Un creux de 30 × 9 mm, à côté de la prise USB-C, reçoit une étiquette visible
  dans la pile.

## Ordre des essais

1. Éprouvette Jacdac : poser la carte dessus, câble branché sur J5. Le connecteur
   ne doit pas toucher la traverse, et doit pouvoir se retirer à plat. Le câble
   doit tenir dans son passage de 5,5 mm (`passage_cable`).
2. Ajustement des pions, avec deux exemplaires de l'éprouvette des trous de la
   [table Jacdac](../table-jacdac/README.md) (`eprouvette-trous.stl`) : emboîter le pion
   de l'une dans le trou de l'autre. Il doit entrer sans forcer ; sinon, augmenter
   `jeu_pion` (`commun/parametres.py`) et régénérer **tous** les objets : cette cote sert aussi
   à l'éprouvette, à la table et au support V1c.
3. Un plateau de carte, posé sur une table ou sur le socle de la potence.
4. Un second plateau : essayer la pile, câbles branchés.
5. La série.

## Pourquoi cette forme

- Les trois grandes ouvertures n'ont pas de fonction une fois le plateau imprimé : elles économisent la moitié de la
  matière et limitent le décollement des coins.
- Le petit canal ouvert, à côté du bout micro:bit, laisse passer le fil de batterie vers la poche du socle.
- La rainure USB-C n'a de fond que sur les 10 derniers millimètres, pour refermer le cadre.

## Modifier le modèle

Les cotes propres au plateau sont dans `rangement_cartes/parametres.py`, sa forme dans
`rangement_cartes/plateau.py`. Le format commun (cuvette de la carte, pions, pas de la pile)
est dans [`commun/`](../commun/README.md), qui explique aussi l'installation et les tests.
Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter rangement-cartes
```

Après un changement dans `commun/`, lancer la commande sans nom d'objet : elle régénère tout.
