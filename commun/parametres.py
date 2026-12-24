"""Paramètres partagés par les objets du dépôt (mm). Sources : releves.md.

`ParamsCarte` décrit la carte : c'est la base de tout objet. `ParamsLogement` y ajoute le format du logement
du socle de la potence, que suivent aussi les plateaux de rangement et la table Jacdac.

Repère : origine au centre du champ de la caméra (axe optique), au niveau du dessus du circuit de la carte ;
+X vers le montant de la potence ; +Z en haut.

Les valeurs de base sont des champs des dataclasses ; les grandeurs dérivées sont des propriétés, recalculées
pour chaque variante (`dataclasses.replace(PARAMS, rebord=3)`).
"""

import math
from dataclasses import dataclass
from functools import cached_property

from commun import contour


@dataclass(frozen=True)
class ParamsCarte:
    """La carte STeaMi, ses connecteurs et ce qui s'y branche."""

    # --- Circuit et composants -----------------------------------------------------------
    pcb_epaisseur: float = 1.6
    carte_dessous: float = 8.4  # sous la carte : buzzer 3 mm (V1c), connecteurs Grove (V1b)
    carte_dessus: float = 6  # écran (utilisateur, 2026-11-27) ; le D-PAD atteint 5 mm (STEP de la V1c)
    carte_sous: float = 3.73  # connecteur de batterie J1, sous le circuit (STEP de la V1c)
    jeu_carte: float = 0.3
    rebord: float = 2.5  # largeur d'appui du circuit
    decalage_carte: tuple = (0, 0)  # [x, y] : décaler la carte sous l'objectif
    doigt_rayon: float = 9  # encoches pour saisir la carte
    doigt_gerber: tuple = (24.1, -40)  # bord de la carte (repère Gerber), symétrique en X
    carte_bord_nu: float = -54  # sous ce y (Gerber), aucun composant : connecteur micro:bit (pick and place)

    # --- USB-C, Grove, J3 et J4 ----------------------------------------------------------
    usb_angle: float = 16  # degrés, depuis +Y du Gerber vers -X du Gerber
    usb_largeur: float = 14
    usb_profondeur: float = 7.5  # fiche USB-C branchée sous le circuit
    usb_rayon_depart: float = 26  # depuis le centre du bout arrondi (repère Gerber)
    grove_gerber: tuple = ((14, -21), (34, -3))  # V1b : connecteurs Grove sous la carte, [|x| min, y min], [|x| max, y max]
    j3_j4: tuple = ((22.78, -11.88), (6, 4.25), 2.96, 60)  # centre (symétrique en X), corps, hauteur, angle (STEP)

    # --- Pince SWD sur J8 (pied à coulisse, 2026-11-30) ----------------------------------
    j8_gerber: tuple = (-22.57, -34.47)  # centre de J8 (pick and place de la V1c, repère Gerber)
    j8_angle: float = 84  # rotation de J8 : la rangée de pastilles longe le bord de la carte
    pince: tuple = (60.63, 16.22, 21.19)  # pince pogo fermée : longueur, largeur, épaisseur fermée sur la carte
    pince_machoire: float = 5.24  # mâchoire du bas, sous le circuit
    pince_bout: float = 3  # estimation : bout des mâchoires au-delà de J8, vers l'intérieur de la carte
    jeu_pince: float = 1

    # --- Jacdac (pied à coulisse, 2026-11-30) --------------------------------------------
    jacdac_gerber: tuple = ((26.233, 0), (-26.2325, 0))  # J6, J5 (pick and place de la V1c, repère Gerber)
    jacdac: tuple = (14.15, 9.53, 5.03)  # connecteur : longueur jusqu'au câble, largeur, épaisseur
    jacdac_manchon: float = 18.5  # longueur du connecteur avec son manchon (plan jacdac-ddk, 2020-11-28)
    jacdac_cable: tuple = (4.5, 1.5)  # câble plat : largeur, épaisseur (même plan)
    jacdac_recouvrement: float = 4  # estimation : longueur du connecteur engagée sur la carte
    jeu_jacdac: float = 1

    # --- Croix, boutons et LED de la V1c, sur le dessus (STEP et fiche SKRHABE010, 2026-12-24) ---
    croix_gerber: tuple = (-13.5, -40.5)
    croix_manche: tuple = (1.95, 3.3, 5)  # manche carré, dans l'axe de la carte : côté, z du bas, z du sommet
    croix_pivot: float = 0.49  # hauteur du centre de rotation du manche
    menu_gerber: tuple = (0, -40.5)
    bouton_a_gerber: tuple = (14.5, -36.5)
    bouton_b_gerber: tuple = (10.5, -40.5)
    bouton_sommet: float = 3.8  # poussoir au repos
    bouton_corps: float = 3.65  # hauteur du corps autour du poussoir ; 3,35 dans le STEP, valeur prudente gardée
    led_rgb_gerber: tuple = (0, -32)
    led_dap_com_gerber: tuple = (12.63, -29.42)  # milieu des deux LED
    trous_bas_gerber: tuple = ((-21.57, -54.21), (21.61, -54.21))  # les deux trous du bout micro:bit près des bords
    trou_bas_diametre: float = 4

    # --- Grandeurs dérivées --------------------------------------------------------------
    @property
    def carte_rotation(self):  # carte non tournée ; ParamsLogement peut la tourner
        return 0

    @property
    def carte_bbox(self):
        return contour.lire()[0]

    @property
    def carte_contour(self):
        return contour.lire()[1]

    @property
    def carte_centre(self):
        (x0, y0), (x1, y1) = self.carte_bbox
        return ((x0 + x1) / 2, (y0 + y1) / 2)

    def carte_point(self, p):
        """Point du repère du Gerber exprimé dans le repère de la potence."""
        qx, qy = p[0] - self.carte_centre[0], p[1] - self.carte_centre[1]
        a = math.radians(self.carte_rotation)
        return (
            self.decalage_carte[0] + qx * math.cos(a) - qy * math.sin(a),
            self.decalage_carte[1] + qx * math.sin(a) + qy * math.cos(a),
        )

    @property
    def z_creux(self):
        return self.pcb_epaisseur + self.carte_dessous + 1

    @cached_property
    def cuvette_coins(self):
        (x0, y0), (x1, y1) = self.carte_bbox
        return tuple(self.carte_point(c) for c in ((x0, y0), (x1, y1), (x0, y1), (x1, y0)))


@dataclass(frozen=True)
class ParamsLogement(ParamsCarte):
    """Format du logement du socle : celui du support de carte, des plateaux de rangement et de la table Jacdac."""

    capteur_rotation: float = 90  # 90 : le grand côté de l'image suit Y
    socle_min: tuple = (158, 120)  # [grand côté, petit côté] : couvre le champ jusqu'à objectif_carte = 126
    support_epaisseur: float = 13  # support de carte : creux de 11 mm + 2 mm de fond
    jeu_support: float = 0.2  # entre le support et les parois du logement
    logement_x_max: float = 44  # paroi du logement côté poteau ; ouvert côtés -X et +Y

    # --- Pions du logement, puis pions de pile des plateaux ------------------------------
    pion: tuple = (4, 3)  # pions de placement : diamètre, hauteur (imprimés avec le socle)
    jeu_pion: float = 0.1  # trou Ø 4,2 : support placé au dixième
    boutonniere: float = 2  # la boutonnière du pion 2 laisse ±2 mm selon X
    pions_pile: tuple = ((39, 70), (-55, -33))  # dans un trou rond, puis dans une boutonnière selon X
    boutonniere_pile: float = 1  # ±1 mm selon X ; diamètre, hauteur et jeu : ceux des pions du banc

    # --- Batterie : poche du socle et tunnel du fil --------------------------------------
    batterie: tuple = (40, 20, 10)
    batterie_position: tuple = (58, -52)  # coin de la poche (x, y), hors champ, du côté du connecteur micro:bit
    tunnel: tuple = (8, 6)  # largeur, hauteur du tunnel du fil de batterie

    # --- Grandeurs dérivées --------------------------------------------------------------
    @property
    def carte_rotation(self):
        # capteur_rotation = 90 : carte non tournée, J8 (SWD) du côté opposé au montant
        return 0 if self.capteur_rotation == 90 else 90

    @property
    def socle_xy(self):
        return (self.socle_min[1], self.socle_min[0]) if self.capteur_rotation == 90 else self.socle_min

    @property
    def cuvette_y_min(self):
        return min(c[1] for c in self.cuvette_coins) - self.jeu_carte

    @property
    def logement(self):
        # ouvert côtés -X et +Y, bas à 2 mm sous la cuvette de la V1c
        return (
            (-self.socle_xy[0] / 2 - 1, self.cuvette_y_min - 2),
            (self.logement_x_max, self.socle_xy[1] / 2 + 1),
        )

    @property
    def pions(self):  # pion 1 : trou rond ; pion 2 : boutonnière
        return tuple((x, self.logement[0][1] + 2.5) for x in (5, -50))


@dataclass(frozen=True)
class ParamsEC30:
    """Table percée pour les modules Jacdac au format EC30, picots et potelets. Sources : ../table-jacdac/releves.md."""

    grille: tuple = (10, 12)  # trous : colonnes, rangées
    grille_pas: float = 10  # pas des trous de fixation EC30
    grille_origine: tuple = (0, 0)  # premier trou
    table_epaisseur: float = 4

    picot_tige: tuple = (4, 3.8)  # diamètre, longueur : ne dépasse pas sous la table
    jeu_tige: float = 0.1  # par côté : trou 3 de l'éprouvette, le picot entre et sort sans forcer (2026-12-22)
    serrage_tige: float = 0.1  # par côté : la tige fendue, au repos, dépasse le trou ; ses moitiés se referment (2026-12-24)
    picot_fente: tuple = (0.8, 3)  # largeur, entame au-dessus de la tige : les moitiés font ressort
    picot_meplat: float = 1.3  # de l'axe au méplat d'impression : le téton (Ø 2,9) touche encore le plateau
    chanfrein_tige: float = 0.4  # bout des tiges et entrée des trous : pied d'éléphant de la première couche
    picot_collerette: tuple = (5, 6)  # diamètre, hauteur : le connecteur branché passe sous le module
    picot_teton: tuple = (2.9, 3)  # diamètre, hauteur, pour le trou EC30 de 3,1 mm
    potelet: tuple = (6, 25, 9)  # diamètre, hauteur, diamètre de la tête
    module_bord: tuple = (2.5, 1.5)  # EC30 : du trou au bord, puis dépassement du connecteur
