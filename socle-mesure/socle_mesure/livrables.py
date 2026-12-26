"""Fichiers produits pour le socle de mesure : pièces à imprimer (posées à plat, par nom de fichier) et plans."""

from socle_mesure.parametres import PARAMS
from socle_mesure.plans import PLANS
from socle_mesure.socle import panneau, socle_a_plat

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {"socle": socle_a_plat, "ecran-anti-lueur": panneau}
