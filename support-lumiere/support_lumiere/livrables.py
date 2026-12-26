"""Fichiers produits pour le support du Light Sensor : pièce à imprimer (posée à plat) et plan."""

from support_lumiere.parametres import PARAMS
from support_lumiere.plans import PLANS
from support_lumiere.support import support_a_plat

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {"support": support_a_plat}
