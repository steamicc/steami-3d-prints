"""Paramètres de la table Jacdac, au format EC30 (mm). Sources : ../releves.md et ../../commun/releves.md.

EC30 : github.com/jacdac/jacdac-docs, ddk/design/ec30.
"""

from dataclasses import dataclass

from commun.parametres import ParamsEC30, ParamsLogement


@dataclass(frozen=True)
class ParamsTable(ParamsEC30, ParamsLogement):
    # --- Table ---------------------------------------------------------------------------
    grille: tuple = (10, 12)  # trous : colonnes, rangées
    grille_origine: tuple = (-53, -39.5)  # premier trou
    jupe: float = 3  # épaisseur de la jupe
    jupe_moins_y: float = 1.8  # côté -Y : la jupe passe à côté de la carte du dessous
    jupe_passage: float = 6  # hauteur libre devant J5, au-dessus du circuit du dessous
    jupe_prise: float = 30  # longueur des ouvertures pour les doigts, sous la table, côtés ±X
    jupe_prise_y: tuple = (50, 45)  # leurs centres : côté -X, côté +X
    bossage_rayon: float = 4.6  # autour des trous des pions, sous la table
    bossage_retrait: float = 1  # entre le bossage du pion 1 et le circuit du dessous


PARAMS = ParamsTable()
