"""Fichiers produits pour la table Jacdac : pièces à imprimer (posées à plat, par nom de fichier) et plans."""

from commun import ec30
from table_jacdac import table
from table_jacdac.parametres import PARAMS
from table_jacdac.plans import PLANS

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {
    "table-jacdac": table.table_jacdac_a_plat,
    "picot": ec30.picot_a_plat,
    "potelet": ec30.potelet_a_plat,
    "eprouvette-trous": table.eprouvette_trous_a_plat,
}
