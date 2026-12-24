"""Paramètres du rangement des cartes (mm). Sources : ../../commun/releves.md."""

from dataclasses import dataclass

from commun.parametres import ParamsLogement


@dataclass(frozen=True)
class ParamsRangement(ParamsLogement):
    jeu_j3_j4: float = 1  # autour de J3 et J4, pris sur le rebord
    plateau_rebord_epaisseur: float = 2.5  # rebord d'appui du circuit, ouvert par le dessous
    plateau_usb_profondeur: float = 8.5  # rainure USB-C : la fiche peut partir de z = -1,6
    plateau_usb_degagement: float = 1  # sous le plateau, au-dessus de la fiche de la carte du dessous
    jeu_traverse: float = 1  # entre le bout du manchon, connecteur sorti de la carte, et la traverse
    encoche_cable: tuple = (3, 1)  # profondeur dessus, dessous : il reste 9 mm de traverse
    passage_cable: float = 5.5  # largeur des encoches : celle du câble, et 0,5 mm de jeu par côté
    etiquette: tuple = (30, 9, 0.4)  # creux pour l'étiquette, face +Y : largeur, hauteur, profondeur
    etiquette_x: float = 20  # centre, à l'écart de la rainure USB-C


PARAMS = ParamsRangement()
