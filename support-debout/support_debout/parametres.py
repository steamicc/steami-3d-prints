"""Paramètres du support de carte debout (mm).

Repère : X de gauche à droite, vu de l'écran ; Y vers l'arrière, y = 0 sur le dessus du circuit ; z = 0 sous la carte,
bout micro:bit en bas. Les cotes de la carte viennent de `commun` ; celles d'ici sont des choix, à régler après essai.
"""

from dataclasses import dataclass

from commun.parametres import ParamsCarte


@dataclass(frozen=True)
class ParamsSupportDebout(ParamsCarte):
    # --- Rainures : elles tiennent les deux bords du bout micro:bit ---------------------------
    rainure_hauteur: float = 20  # sous J8 (y = -38 du Gerber) et sous le milieu des boutons
    rainure_x: float = 22  # |x| où commence l'appui sur le circuit : pas de composant monté au-delà
    jeu_rainure: float = 0.15  # par côté, dans l'épaisseur du circuit
    entree: float = 1.5  # évasement du haut des rainures
    levre: float = 3  # épaisseur devant la carte
    joue: float = 5.8  # matière au bord de la carte
    # --- Plaque d'appui des doigts, derrière la carte -----------------------------------------
    recul: float = 6  # du dessous du circuit à la plaque : place des composants (3,73 au plus)
    plaque: tuple = (4, 32)  # épaisseur, hauteur : derrière A, B et la croix
    nervure: tuple = (5, 26)  # épaisseur, longueur au pied
    # --- Base ---------------------------------------------------------------------------------
    base: tuple = (90, 25, 62, 4)  # largeur, longueur devant et derrière le circuit, épaisseur
    base_coin: float = 5
    # --- Attache du câble USB, qui redescend derrière ------------------------------------------
    attache: tuple = (20, 18)  # largeur, longueur
    attache_tunnel: tuple = (12, 3.3, 2.5)  # largeur, hauteur, matière au-dessus : bande scratch ou serre-câble
    # --- Repères gravés -----------------------------------------------------------------------
    capteur_gerber: tuple = (21.75, 7.37)  # VL53L1X, U11 (pick and place de la V1c)
    capteur_sommet: float = 1.7  # face du capteur au-dessus du circuit (STEP de la V1c)
    trait: tuple = (0.8, 0.6)  # largeur, profondeur

    @property
    def joue_x(self):
        """|x| extérieur des joues."""
        return self.carte_bbox_bas + self.jeu_carte + self.joue

    @property
    def carte_bbox_bas(self):
        """Demi-largeur de la carte dans les rainures."""
        return max(abs(x) for x, y in self.carte_contour if y < self.carte_bbox[0][1] + self.rainure_hauteur)

    @property
    def plaque_y(self):
        """Face avant de la plaque d'appui."""
        return self.pcb_epaisseur + self.recul

    @property
    def capteur(self):
        """Centre de la face du capteur de distance."""
        x, y = self.capteur_gerber
        return (x, -self.capteur_sommet, y - self.carte_bbox[0][1])


PARAMS = ParamsSupportDebout()
