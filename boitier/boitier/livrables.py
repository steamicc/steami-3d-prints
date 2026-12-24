"""Fichiers produits pour le boîtier : pièces à imprimer (posées à plat, par nom de fichier) et plans."""

from boitier import capuchons, facade
from boitier.parametres import PARAMS
from boitier.plans import PLANS

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {
    "eprouvette-facade": facade.eprouvette_facade_a_plat,
    "croix": capuchons.croix_a_plat,
    "croix-large": capuchons.croix_large_a_plat,
    "capuchon-menu": capuchons.capuchon_menu_a_plat,
    "capuchon-ab": capuchons.capuchon_ab_a_plat,
}
