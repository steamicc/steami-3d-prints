"""Fichiers produits pour l'établi Jacdac : l'éprouvette, un bloc miniature aux mêmes jeux que le bloc réel, et son plan."""

from etabli_jacdac import bloc, tiroir
from etabli_jacdac.parametres import EPROUVETTE, PARAMS
from etabli_jacdac.plans import PLANS

__all__ = ["PARAMS", "PIECES", "PLANS"]

PIECES = {
    "eprouvette-bloc": lambda p: bloc.bloc_a_plat(EPROUVETTE),
    "eprouvette-tiroir": lambda p: tiroir.tiroir_a_plat(EPROUVETTE),
    "eprouvette-cle": lambda p: bloc.cle_a_plat(EPROUVETTE),
    "eprouvette-cloison-longue": lambda p: tiroir.cloison_longue_a_plat(EPROUVETTE),
    "eprouvette-cloison-courte": lambda p: tiroir.cloison_courte_a_plat(EPROUVETTE, 2),
    "pion-carte": bloc.pion_carte_a_plat,
}
