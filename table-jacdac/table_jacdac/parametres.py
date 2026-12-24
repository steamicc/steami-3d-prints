"""Paramètres de la table Jacdac, au format EC30 (mm). Sources : ../releves.md et ../../commun/releves.md.

EC30 : github.com/jacdac/jacdac-docs, ddk/design/ec30.
"""

from dataclasses import dataclass

from commun.parametres import ParamsLogement


@dataclass(frozen=True)
class ParamsTable(ParamsLogement):
    # --- Table ---------------------------------------------------------------------------
    grille: tuple = (10, 12)  # trous : colonnes, rangées
    grille_pas: float = 10  # pas des trous de fixation EC30
    grille_origine: tuple = (-53, -39.5)  # premier trou
    table_epaisseur: float = 4
    jupe: float = 3  # épaisseur de la jupe
    jupe_moins_y: float = 1.8  # côté -Y : la jupe passe à côté de la carte du dessous
    jupe_passage: float = 6  # hauteur libre devant J5, au-dessus du circuit du dessous
    jupe_prise: float = 30  # longueur des ouvertures pour les doigts, sous la table, côtés ±X
    jupe_prise_y: tuple = (50, 45)  # leurs centres : côté -X, côté +X
    bossage_rayon: float = 4.6  # autour des trous des pions, sous la table
    bossage_retrait: float = 1  # entre le bossage du pion 1 et le circuit du dessous

    # --- Picots et potelets --------------------------------------------------------------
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


PARAMS = ParamsTable()
