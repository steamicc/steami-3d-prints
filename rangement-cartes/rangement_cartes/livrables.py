"""Fichiers produits pour le rangement des cartes : pièces à imprimer (posées à plat, par nom de fichier) et plans."""

from rangement_cartes import plateau
from rangement_cartes.parametres import PARAMS
from rangement_cartes.plans import PLANS

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {
    "plateau-carte": plateau.plateau_carte_a_plat,
    "eprouvette-jacdac": plateau.eprouvette_jacdac_a_plat,
}
