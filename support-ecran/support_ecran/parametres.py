"""Paramètres du support de l'écran (mm). Sources : ../releves.md.

Repère du Gerber : origine au centre du bout arrondi de la carte et de l'écran, +Y vers le bout arrondi ;
z = 0 sur le dessus du circuit. La pièce est symétrique en X, sauf le passage de la nappe.
"""

import math
from dataclasses import dataclass

from commun.parametres import ParamsCarte


@dataclass(frozen=True)
class ParamsEcran(ParamsCarte):
    epaisseur: float = 5.7
    arrondi: float = 1  # arête du dessus, tout autour
    # --- Contour : un disque prolongé par une languette ------------------------------------
    rayon: float = 19.5
    languette: tuple = (22.12, -25.545, -21.545)  # largeur, y du bout, y où commence le raccord avec le disque
    languette_coin: float = 1.7
    raccord_tangente: float = 2  # longueur des tangentes de la courbe entre la languette et le disque
    # --- Logement de l'écran, ouvert par le dessus -------------------------------------------
    ecran_rayon: float = 18
    ecran_fond: float = 3.75  # hauteur du fond, sur lequel repose l'écran
    col_haut: tuple = (7.95, -18)  # le logement se prolonge vers la languette : début du bord droit
    col_bas: tuple = (6.89711538461539, -20.1478846153846)  # fin du bord droit
    col_bout: tuple = (5.5, -21.545)  # bout du logement, après un pan à 45°
    col_rayon: float = 6  # arrondi entre le disque et le col
    # --- Creux sous l'écran, et passage de la nappe ------------------------------------------
    creux_rayon: float = 16.899189329669
    nappe_fond: float = 3.45
    nappe_x: tuple = (-6.95, 5.5)
    nappe_arrondi: float = 1
    # --- Fixation, sur les quatre trous du circuit -------------------------------------------
    trou_rayon: float = 1.45
    trous_avant: tuple = (14.01, 9.45)  # symétriques en X, dans un bossage
    bossage_rayon: float = 2.95
    trous_languette: tuple = (8.7, -23.3)  # symétriques en X, borgnes
    trou_languette_fond: float = 3.75
    trou_languette_conge: float = 1.2  # fond arrondi : il s'imprime sans support

    @property
    def col_centre(self):
        """Centre de l'arrondi du col (côté +X) : tangent au logement de l'écran, il passe par col_haut."""
        x, y = self.col_haut
        d, r = math.hypot(x, y), self.ecran_rayon + self.col_rayon
        a = (r * r - self.col_rayon**2 + d * d) / (2 * d)
        h = math.sqrt(r * r - a * a)
        return (a * x - h * y) / d, (a * y + h * x) / d

    @property
    def col_tangence(self):
        """Point où l'arrondi du col rejoint le logement de l'écran."""
        k = self.ecran_rayon / (self.ecran_rayon + self.col_rayon)
        return self.col_centre[0] * k, self.col_centre[1] * k

    @property
    def raccord(self):
        """Point du disque où commence le raccord vers la languette, à la hauteur de col_tangence."""
        y = self.col_tangence[1]
        return math.sqrt(self.rayon**2 - y * y), y


PARAMS = ParamsEcran()
