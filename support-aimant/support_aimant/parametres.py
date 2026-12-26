"""Paramètres de l'éprouvette du support du Magnet Sensor (mm).

Repère : X en travers, Y du module vers l'aimant ; y = 0 sur la face avant du porte-module (fente A),
z = 0 au fond des fentes. Cotes du module : format EC30 du catalogue Jacdac, non vérifiées sur un module.
"""

from dataclasses import dataclass

from commun.parametres import ParamsCarte, ParamsEC30


@dataclass(frozen=True)
class ParamsSupportAimant(ParamsEC30, ParamsCarte):
    # --- Plaques, debout dans les fentes ---------------------------------------------------
    plaque: tuple = (36, 40)  # largeur, hauteur depuis le fond de la fente
    axe: float = 25.5  # hauteur du centre du module et de l'aimant
    porte_module: float = 4  # épaisseur : la tige d'un picot n'en dépasse pas
    porte_aimant: float = 2.4
    chanfrein_plaque: float = 0.4  # bas de la plaque : entrée facile
    grille_origine: tuple = (-10, 15.5)  # trous du porte-module, autour de (0, axe)
    trous_module: tuple = ((0, 0), (2, 0), (0, 2), (2, 2))
    repere: tuple = (28, 0.8, 0.6)  # croix gravée du porte-aimant : longueur, largeur, profondeur
    # --- Fentes ----------------------------------------------------------------------------
    distances: tuple = tuple(range(5, 65, 5))  # du circuit du module à la face arrière du porte-aimant, module en A
    recul_b: float = 7.5  # fente B du porte-module : ajoute 7,5 aux distances, donc un pas de 2,5
    jeu_fente: float = 0.1  # par côté
    fente_profondeur: float = 10
    # --- Base ------------------------------------------------------------------------------
    fond: float = 3
    bord: float = 4  # matière autour des fentes
    marge_chiffres: float = 14  # bande gravée, côté +X
    chiffre: tuple = (3, 5.4, 0.7, 0.6)  # largeur, hauteur, trait, profondeur

    @property
    def circuit(self):
        """y de la face du circuit tournée vers l'aimant, module en A."""
        return self.picot_collerette[1] + self.pcb_epaisseur


PARAMS = ParamsSupportAimant()
