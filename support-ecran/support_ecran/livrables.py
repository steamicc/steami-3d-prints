"""Fichiers produits pour le support de l'écran : pièce à imprimer (posée à plat) et plan."""

from support_ecran.parametres import PARAMS
from support_ecran.plans import PLANS
from support_ecran.support import support

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {"support-ecran": support}
