"""Paramètres du support du Light Sensor (mm).

Repère : module au centre, connecteurs selon X ; z = 0 sur la face qui porte le module, le support est dessous.
Cotes du module : format EC30 du catalogue Jacdac, non vérifiées sur un module. Celles d'ici sont des choix.
"""

from dataclasses import dataclass

from commun.parametres import ParamsCarte, ParamsEC30


@dataclass(frozen=True)
class ParamsSupportLumiere(ParamsEC30, ParamsCarte):
    # --- Face percée : trous (colonne, rangée) au pas de 10, le module au centre -------------
    grille_origine: tuple = (-20, -20)
    trous_module: tuple = ((1, 1), (3, 1), (1, 3), (3, 3))
    trous_feuille: tuple = ((0, 0), (4, 0), (0, 4), (4, 4))  # quatre picots de plus y portent une feuille blanche
    # --- Pont ------------------------------------------------------------------------------
    pont: tuple = (90, 54)  # longueur selon X, largeur de la face : les parois restent à côté des trous
    hauteur: float = 40
    paroi: float = 3
    inclinaison: float = 15  # posé sur sa paroi -Y, la face se relève d'autant : le module repose sur ses picots
    echancrure: tuple = (50, 20)  # ouverture des parois : il reste quatre pieds
    # --- Retenue du câble : une bande scratch passe dans la fente et autour du bord ------------
    fente: tuple = (34, 37.5)  # |x| intérieur, |x| extérieur
    bande: tuple = (12, 2.5)  # largeur, place pour l'épaisseur
    jeu_bande: float = 0.5  # par côté


PARAMS = ParamsSupportLumiere()
