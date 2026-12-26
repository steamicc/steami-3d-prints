"""Fichiers produits pour le support de carte debout : la pièce à imprimer et son plan."""

from support_debout.parametres import PARAMS
from support_debout.plans import PLANS
from support_debout.support import support_a_plat

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {"support": support_a_plat}
