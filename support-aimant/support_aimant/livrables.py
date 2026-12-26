"""Fichiers produits pour le support du Magnet Sensor : l'éprouvette, à imprimer d'abord, et ses plans."""

from support_aimant import eprouvette as s
from support_aimant.parametres import PARAMS
from support_aimant.plans import PLANS

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {
    "eprouvette-base": s.base_a_plat,
    "eprouvette-porte-module": s.porte_module,
    "eprouvette-porte-aimant": s.porte_aimant,
}
