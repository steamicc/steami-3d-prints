"""Fichiers produits pour la potence photo : pièces à imprimer (posées à plat, par nom de fichier) et plans."""

from dataclasses import replace

from support_photo import cale, poteau, socle, support, tete
from support_photo.parametres import PARAMS
from support_photo.plans import PLANS

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {
    "bras": tete.bras_a_plat,
    "socle": socle.socle_a_plat,
    "support-v1c": support.support_v1c_a_plat,
    "poteau": poteau.poteau_a_plat,
    "gabarit-carte": support.gabarit_carte_a_plat,
}
for _e in range(1, 6):
    PIECES[f"cale-{_e}"] = lambda p, e=_e: cale.cale(replace(p, cale_epaisseur=e))
