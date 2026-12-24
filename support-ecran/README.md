# Support de l'écran

La pièce qui tient l'écran rond de la STeaMi V1c au-dessus du circuit. L'imprimer permet par
exemple de remplacer un support cassé.

**État au 2026-12-24** : forme identique à la pièce d'origine. Un tirage fait à partir de ce
dépôt n'a pas encore été essayé.

## Imprimer

| Pièce | Fichier | Position | Supports |
|---|---|---|---|
| Support de l'écran | `stl/support-ecran.stl` | à plat, logement de l'écran vers le haut | aucun |

La pièce mesure 39 × 45 × 5,7 mm. Elle existe aussi en STEP (`step/`), et les cotes à vérifier
sur un tirage sont sur le plan [`plans/support-ecran.svg`](plans/support-ecran.svg).

## Monter

- Le support se pose sur le dessus de la carte, face plate contre le circuit, languette vers
  le connecteur micro:bit. Ses quatre trous de Ø 2,9 mm tombent en face des trous de Ø 3 mm du
  circuit. Quatre vis **M3 × 4** se mettent
  par le dessous de la carte.
- Les deux trous de la languette sont borgnes : une vis ne doit pas y entrer de plus de
  2,5 mm. Avec les 1,6 mm du circuit, une vis plus longue que 4 mm abîmerait la pièce.
- L'écran se pose dans le logement rond de Ø 36 mm, sa nappe du côté de la languette.
  Elle passe sous l'écran pour rejoindre son connecteur, sur le circuit.

## Modifier le modèle

La pièce a été dessinée dans Onshape, puis réécrite ici en Python : la source est maintenant
ce dossier. Les cotes sont dans `support_ecran/parametres.py`, avec leur origine dans
[`releves.md`](releves.md) ; la forme est dans `support_ecran/support.py`. Installation et tests :
[`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter support-ecran
```
