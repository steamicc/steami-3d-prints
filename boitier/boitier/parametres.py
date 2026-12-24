"""Paramètres du boîtier (mm). Ceux de la carte sont dans commun/parametres.py.

Repère du Gerber : origine au centre du bout arrondi, +Y vers l'USB, vu de face ; z = 0 sur le dessus du circuit.
"""

from dataclasses import dataclass

from commun.parametres import ParamsCarte


@dataclass(frozen=True)
class ParamsBoitier(ParamsCarte):
    # --- Coque ---------------------------------------------------------------------------
    paroi: float = 2
    jeu_contour: float = 0.5  # autour du circuit
    facade_dessous: float = 6.3  # 0,3 au-dessus de l'écran
    facade_epaisseur: float = 2
    chanfrein_trou: float = 0.2  # bord avant des trous, contre la première couche écrasée ; plus, la cloison A-B serait trop mince

    # --- Appuis de la façade sur le circuit ------------------------------------------------
    pion_diametre: float = 3.7  # dans les trous Ø 4 du bout micro:bit
    pion_epaule: float = 6
    colonne: tuple = (20.5, -29, 2)  # x (symétrique), y, rayon

    # --- Trous des LED ---------------------------------------------------------------------
    trou_led_rgb: float = 5
    trou_led_dap_com: float = 3

    # --- Capuchons -------------------------------------------------------------------------
    depassement: float = 1.2  # devant la façade
    arete: float = 0.5  # chanfrein du dessus
    # croix : longueur de bout en bout, largeur des bras
    croix: tuple = (13, 4.5)
    croix_jeu: float = 1.2  # bascule du manche et jeu de la croix dessus : jusqu'à 1,1 mm au niveau de la façade
    croix_collerette: tuple = (10.4, 3.4, 5.1)  # côté du carré, z du bas, z du haut ; plus large, elle buterait sur la façade
    croix_jeu_manche: float = 0.05  # par côté
    croix_jeu_manche_large: float = 0.1  # croix de rechange, si la première n'entre pas
    croix_entree: float = 0.2  # chanfrein d'entrée du trou carré : guide le manche, compense la première couche écrasée
    fleche: tuple = (4.9, 1.8, 0.4)  # distance de la pointe au centre, taille, profondeur
    # Menu, A et B : la collerette monte à 45° jusqu'à l'aplomb du bord du trou, à 0,3 mm de la façade
    menu_diametre: float = 6
    ab: tuple = (8, 4)  # longueur, largeur
    ab_angle: float = -45  # perpendiculaire à la ligne A-B
    bouton_jeu: float = 0.3  # par côté, dans le trou
    collerette_debord: float = 0.85  # au-delà du trou
    collerette_bas: float = 4.4
    collerette_jeu: float = 0.3  # sous la façade
    bouton_garde: float = 0.2  # au-dessus du poussoir au repos
    talon: float = 3.4  # diamètre du talon qui appuie sur le poussoir

    # --- Éprouvette ------------------------------------------------------------------------
    eprouvette_haut: float = -26.5  # y de la coupe : sous le support de l'écran
    gorges: tuple = (-29.5, -52)  # y des deux élastiques
    gorge: tuple = (3, 0.8)  # largeur, profondeur

    @property
    def facade_dessus(self):
        return self.facade_dessous + self.facade_epaisseur

    @property
    def capuchon_dessus(self):
        return self.facade_dessus + self.depassement


PARAMS = ParamsBoitier()
