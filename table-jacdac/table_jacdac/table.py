"""Table Jacdac : table percée au pas EC30, au format des plateaux. Picots et potelets : commun/ec30.py."""

from build123d import Pos, Rot

from commun.carte import repere_carte, repere_jacdac
from commun.ec30 import tronc, trou
from commun.formes import boite, cylindre, oblong
from commun.logement import bloc, gabarit, trous_de_pile, trous_des_pions, verifier_logement

# (module, colonne, rangée) du premier trou ; les deux dernières rangées restent aux câbles et au concentrateur
RANGEMENT_KIT_A = [
    ("curseur", 0, 0), ("bouton rotatif", 6, 0),
    ("bouton carré", 0, 3), ("lumière", 4, 3), ("aimant", 7, 3),
    ("anneau", 0, 6), ("bouton carré", 4, 6),
]


def bossages(p):
    """Matière sous la table, autour des trous des pions du banc et de la pile (sans les trous)."""
    d, e, t = 2 * p.bossage_rayon, p.support_epaisseur, p.table_epaisseur
    (x1, y1), (x2, y2) = p.pions
    (x3, y3), (x4, y4) = p.pions_pile
    bas = -e + p.bossage_retrait  # le pion 1 tombe au-dessus du bord de la carte du dessous
    volume = cylindre(x1, y1, bas, p.bossage_rayon, -t - bas)
    volume += Pos(x2, y2, -e) * oblong(2 * p.boutonniere, d, e - t)
    volume += cylindre(x3, y3, -e, p.bossage_rayon, e - t)
    volume += Pos(x4, y4, -e) * oblong(2 * p.boutonniere_pile, d, e - t)
    return volume & bloc(p)


def passages(p):
    """Ouvertures de la jupe : câble Jacdac de la carte du dessous, et prises pour les doigts sous la table."""
    e = p.support_epaisseur
    largeur = p.jacdac[1] + 2 * p.jeu_jacdac
    _, ergot = p.jacdac_gerber  # J5, seul accessible dans la pile
    volume = repere_carte(p, repere_jacdac(p, ergot, boite(0, -largeur / 2, -e - 1, 100, largeur, p.jupe_passage + 1)))
    (x0, _), (x1, _) = gabarit(p)
    longueur = p.jupe_prise
    for x, y in ((x0 - 1, p.jupe_prise_y[0]), (x1 - p.jupe - 1, p.jupe_prise_y[1])):
        volume += boite(x, y - longueur / 2, -e - 1, p.jupe + 2, longueur, e - p.table_epaisseur + 1)
    return volume


def table_jacdac(p):
    """Table percée sur une jupe, en place dans le logement du socle (dessus à z = 0)."""
    verifier_logement(p)
    e, t, j = p.support_epaisseur, p.table_epaisseur, p.jupe
    (x0, y0), (x1, y1) = gabarit(p)
    piece = bloc(p) - boite(x0 + j, y0 + p.jupe_moins_y, -e - 1, x1 - x0 - 2 * j, y1 - y0 - j - p.jupe_moins_y, e - t + 1)
    piece = piece - passages(p) + bossages(p) - trous_des_pions(p) - trous_de_pile(p)
    r = p.picot_tige[0] / 2 + p.jeu_tige
    trous = [trou(p, c, g) for c in range(p.grille[0]) for g in range(p.grille[1])]
    k = p.chanfrein_tige
    return piece - [cylindre(x, y, -t, r, t + 1) for x, y in trous] - [Pos(x, y, 0) * tronc(-k, r, r + k, k) for x, y in trous]


def table_jacdac_a_plat(p):
    """Table pour l'impression : retournée, le dessus sur le plateau d'impression."""
    return Rot(180, 0, 0) * table_jacdac(p)


def eprouvette_trous_a_plat(p):
    """Essai des jeux : cinq trous de tige (1 à 5 encoches : 0 à 0,2 mm de jeu par côté), un pion et son trou.

    Les tiges s'essaient par la face imprimée sur le plateau (z = 0), comme sur la table.
    """
    t, k = p.table_epaisseur, p.chanfrein_tige
    piece = boite(0, 0, 0, 76, 24, t)
    for i in range(5):
        x = 8 + 12 * i
        r = p.picot_tige[0] / 2 + 0.05 * i
        piece -= [cylindre(x, 12, -1, r, t + 2), Pos(x, 12, 0) * tronc(0, r + k, r, k)]
        piece -= [boite(x - 4 + 2 * k, -1, -1, 1, 3, t + 2) for k in range(i + 1)]
    piece -= cylindre(68, 6, -1, p.pion[0] / 2 + p.jeu_pion, t + 2)
    return piece + cylindre(68, 17, t - 0.01, p.pion[0] / 2, p.pion[1] + 0.01)
