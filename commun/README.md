# Modèle partagé

Les pièces sont écrites en Python avec [build123d](https://build123d.readthedocs.io)
(noyau OpenCascade). Ce dossier contient ce que les objets partagent ; il ne produit aucune
pièce.

| Fichier | Rôle |
|---|---|
| `parametres.py` | cotes de la carte (`ParamsCarte`), format du logement (`ParamsLogement`) et grille Jacdac (`ParamsEC30`), avec leur origine |
| `releves.md` | mesures de la carte et de ses câbles |
| `carte.py`, `contour.py`, `carte_contour.json` | placement et contour de la carte, volumes de contrôle (pince, Jacdac, USB-C, Grove) |
| `logement.py` | format des plateaux et du socle : contour, pions, pile, passage de la batterie |
| `ec30.py` | grille percée, picots, potelets et modules Jacdac |
| `formes.py`, `plans.py` | formes simples, dessin des plans cotés |
| `objets.py`, `exporter.py` | recherche des objets, export des STL, STEP et plans |
| `lecture_stl.py` | lecture des STL pour les tests et les illustrations |

## Installer

Python 3.11 à 3.14 ; la CI utilise la 3.13. Toutes les dépendances sont épinglées dans
`requirements.txt`. Depuis la racine du dépôt :

```bash
uv venv --python 3.13 ~/venvs/build123d
VIRTUAL_ENV=~/venvs/build123d uv pip install -r requirements.txt
```

## Exporter

Après une modification, régénérer les STL, les STEP et les plans cotés :

```bash
~/venvs/build123d/bin/python -m commun.exporter                       # tous les objets
~/venvs/build123d/bin/python -m commun.exporter table-jacdac --stl    # un objet ; ou --step, --plans
```

Après un changement dans `commun/`, exporter tous les objets : ils en dépendent tous.

## Tester

```bash
~/venvs/build123d/bin/python -m pytest -q
```

Prévoir environ cinq minutes. Les tests construisent chaque pièce et interrogent sa
géométrie. D'autres vérifient que les STL, STEP et plans versionnés sont à jour. La CI les
lance à chaque PR (job `modele`).

## Ajouter un objet

Un objet est un dossier `mon-objet/` à la racine :

```text
mon-objet/
  README.md         à quoi il sert, comment l'imprimer et l'utiliser
  mon_objet/        le modèle ; livrables.py liste les pièces et les plans
  stl/ step/ plans/ fichiers produits par commun.exporter
  tests/
```

`mon_objet/livrables.py` définit `PARAMS`, `PIECES` (nom de fichier → fonction de `PARAMS`) et
`PLANS` ; celui de [`rangement-cartes/`](../rangement-cartes/rangement_cartes/livrables.py) est un
exemple court. L'export et les tests des livrables trouvent l'objet seuls. Reste à l'ajouter au
tableau du [README](../README.md).

Donner aux fichiers de test un nom unique dans le dépôt (`test_cotes_mon_objet.py`) : deux noms
identiques arrêtent pytest.

Le modèle d'un objet n'importe que `commun` : il se modifie sans toucher aux autres. Les tests
peuvent importer d'autres objets, pour vérifier que les pièces vont ensemble. Pour un
objet qui reçoit la carte, partir de `ParamsCarte` ; pour un objet qui se pose sur le socle ou
dans la pile, partir de `ParamsLogement`.

## Contour de la carte

Il vient du Gerber `donnees/STeaMi.GKO` du dépôt
[steami-reference-design](https://github.com/steamicc/steami-reference-design)
([licence BSD 2-Clause](donnees/LICENCE-reference-design.txt)). Pour le régénérer :

```bash
python3 commun/outils/gerber_contour.py commun/donnees/STeaMi.GKO commun/carte_contour.json
```
