"""Paramètres du socle de mesure et de l'écran anti-lueur (mm).

Repère du Gerber : origine au centre du bout arrondi de la carte, +Y vers l'USB ; z = 0 sur le dessus du circuit.
Les cotes de la carte viennent de `commun` ; celles d'ici sont des choix, à régler après essai.
"""

import math
from dataclasses import dataclass

from commun.parametres import ParamsCarte


@dataclass(frozen=True)
class ParamsSocleMesure(ParamsCarte):
    hauteur_carte: float = 15  # de la table au-dessous du circuit : l'air passe, la fiche USB aussi
    # --- Cadre posé sur la table ---------------------------------------------------------
    cadre: tuple = (45, 53.5, -66, 81)  # longerons : |x| intérieur, |x| extérieur ; y avant, y arrière
    pieds_x: float = 65  # les traverses débordent jusque-là : le panneau, d'un seul côté, ne renverse pas le socle
    cadre_section: tuple = (8, 5)  # largeur des traverses, hauteur
    # --- Appuis de la carte --------------------------------------------------------------
    appui_avant: tuple = (13, 29.5, -54.5)  # |x| min, |x| max, y max : bout micro:bit, sans composant
    appui_arriere: tuple = (8, 13, 33.5)  # y min, y max, |x| max : à côté de l'encoche Jacdac, loin des composants du dessous
    butee: float = 1  # hauteur des butées au-dessus du circuit
    bec: tuple = (1.5, 6, 0.5, 1)  # avancée sur la carte, largeur, jeu au ras du bord, épaisseur du bout
    # --- Retenue du câble USB, dans l'axe de la fiche --------------------------------------
    attache_distance: float = 50  # du bord de la carte au milieu de l'attache : la fiche et son manchon tiennent avant
    attache: tuple = (18, 20)  # le long du câble, en travers
    attache_dessus: float = -5.2  # le câble repose à la hauteur de la prise
    attache_tunnel: tuple = (12, 3.3, 2.5)  # largeur, hauteur, matière au-dessus : serre-câble ou bande scratch
    attache_gorge: float = 1.2  # profondeur de la gorge en V sous le câble
    # --- Écran anti-lueur ----------------------------------------------------------------
    panneau_x: float = 48  # face intérieure : au-delà de la fiche Jacdac et de son manchon (45)
    panneau_epaisseur: float = 2.4
    panneau_y: tuple = (-80, 70)  # centré vers les LED du bas, les plus excentrées
    panneau_z: tuple = (-2, 90)
    encoche: tuple = (7, 1.5)  # passage du câble plat Jacdac : largeur, hauteur au-dessus du circuit
    languettes_y: tuple = (-45, 45)
    languette: tuple = (14, 12.5)  # largeur, longueur
    jeu_panneau: float = 0.15  # par côté
    logement_paroi: float = 3  # matière au bout des logements, selon Y

    @property
    def z_table(self):
        return -self.pcb_epaisseur - self.hauteur_carte

    @property
    def attache_centre(self):
        a, r = math.radians(self.usb_angle), self.carte_bbox[1][1] + self.attache_distance
        return -r * math.sin(a), r * math.cos(a)


PARAMS = ParamsSocleMesure()
