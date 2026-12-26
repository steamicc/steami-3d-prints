"""Support du Light Sensor : un pont qui se pose à plat, ou basculé sur sa paroi inclinée, face à la pièce."""

import math

from build123d import Polygon, Pos, Rot, extrude

from commun import ec30
from commun.formes import boite, cylindre

DEBOUT = Rot(0, 0, 90) * Rot(90, 0, 0)  # (x, y, épaisseur) du dessin -> (Y, Z, X) de la pièce


def profil(p):
    """Section du pont : la face, une paroi droite côté +Y, une paroi rentrante côté -Y."""
    y, h, e, a = p.pont[1] / 2, p.hauteur, p.table_epaisseur, math.radians(p.inclinaison)
    dehors = [-y + z * math.tan(a) for z in (0, e, h)]
    paroi = p.paroi / math.cos(a)
    # sens direct : l'extrusion part vers +X
    return Polygon((dehors[0], 0), (dehors[2], -h), (dehors[2] + paroi, -h), (dehors[1] + paroi, -e),
                   (y - p.paroi, -e), (y - p.paroi, -h), (y, -h), (y, 0), align=None)


def support(p):
    longueur, largeur = p.pont
    e, r, k = p.table_epaisseur, p.picot_tige[0] / 2 + p.jeu_tige, p.chanfrein_tige
    piece = Pos(-longueur / 2, 0, 0) * DEBOUT * extrude(profil(p), amount=longueur)
    ouverture, h = p.echancrure
    piece -= boite(-ouverture / 2, -largeur, -p.hauteur - 1, ouverture, 2 * largeur, h + 1)
    for trou in p.trous_module + p.trous_feuille:
        x, y = ec30.trou(p, *trou)
        piece -= [cylindre(x, y, -e, r, e + 1), Pos(x, y, 0) * ec30.tronc(-k, r, r + k, k)]
    a, b = p.fente
    demi = p.bande[0] / 2 + p.jeu_bande
    for x in (a, -b):
        piece -= boite(x, -demi, -e - 1, b - a, 2 * demi, e + 2)
    return piece.clean()


def support_a_plat(p):
    """Pour l'impression : retourné, la face percée sur le plateau."""
    return Rot(180, 0, 0) * support(p)


def incline(p):
    """Déplacement qui pose le support sur sa paroi -Y : la face regarde vers -Y, relevée."""
    return Rot(90 - p.inclinaison, 0, 0) * Pos(0, p.pont[1] / 2, 0)


def module_pose(p, cables=False):
    return ec30.module(p, ec30.MODULES["lumière"], *p.trous_module[0], cables=cables)
