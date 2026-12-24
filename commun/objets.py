"""Objets du dépôt : un dossier `mon-objet/` qui contient `mon_objet/livrables.py`.

`livrables.py` donne `PARAMS`, `PIECES` (nom de fichier -> fonction de PARAMS) et `PLANS`. Ajouter un objet revient
à créer son dossier : l'export et les tests des livrables le trouvent seuls.
"""

import sys
from importlib import import_module
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]


def paquet(nom):
    return nom.replace("-", "_")


OBJETS = {d.name: d for d in sorted(RACINE.iterdir()) if (d / paquet(d.name) / "livrables.py").is_file()}

for _dossier in OBJETS.values():
    if str(_dossier) not in sys.path:
        sys.path.append(str(_dossier))


def livrables(nom):
    """Module livrables d'un objet, par nom de dossier."""
    return import_module(f"{paquet(nom)}.livrables")
