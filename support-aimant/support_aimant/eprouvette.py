"""Éprouvette du support du Magnet Sensor : une base à fentes, un porte-module et un porte-aimant."""

from build123d import Axis, Pos, Rot

from commun import ec30
from commun.formes import boite, cylindre

DEBOUT = Rot(90, 0, 0)  # (x, y, e) du dessin à plat -> (x, -e, y) : la plaque recule depuis y = 0
# segments allumés, comme sur un afficheur : a haut, b haut droit, c bas droit, d bas, e bas gauche, f haut gauche, g milieu
SEGMENTS = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc",
            "A": "abcefg", "b": "cdefg"}


def signe(p, c, x, y):
    """Boîtes d'un chiffre à graver, centré en (x, y) sur le dessus de la base ; se lit depuis +X, le module à gauche."""
    large, haut, t, prof = p.chiffre
    demi = haut / 2
    seg = {"a": (0, haut - t, large, t), "d": (0, 0, large, t), "g": (0, demi - t / 2, large, t),
           "f": (0, demi - t / 2, t, demi + t / 2), "e": (0, 0, t, demi + t / 2),
           "b": (large - t, demi - t / 2, t, demi + t / 2), "c": (large - t, 0, t, demi + t / 2)}
    # (u, v) du chiffre -> (x - v, y + u) : le haut du chiffre est vers -X
    return [boite(x + demi - v - dv, y - large / 2 + u, p.fente_profondeur - prof, dv, du, prof + 1)
            for u, v, du, dv in (seg[s] for s in SEGMENTS[c])]


def nombre(p, texte, x, y):
    pas = p.chiffre[0] + 1
    debut = y - pas * (len(texte) - 1) / 2
    return [b for i, c in enumerate(texte) for b in signe(p, c, x, debut + i * pas)]


def fentes(p):
    """(nom, y arrière, y avant) des plaques en place, sans jeu."""
    liste = [("b", -p.recul_b - p.porte_module, -p.recul_b), ("A", -p.porte_module, 0)]
    return liste + [(str(d), p.circuit + d - p.porte_aimant, p.circuit + d) for d in p.distances]


def base(p):
    j, h = p.jeu_fente, p.fente_profondeur
    demi = p.plaque[0] / 2 + j
    y0, y1 = fentes(p)[0][1] - j - p.bord, fentes(p)[-1][2] + j + p.bord
    x1 = demi + p.marge_chiffres
    piece = boite(-demi - p.bord, y0, -p.fond, x1 + demi + p.bord, y1 - y0, p.fond + h)
    creux = []
    for nom, a, b in fentes(p):
        creux.append(boite(-demi, a - j, 0, 2 * demi, b - a + 2 * j, h + 1))
        milieu = (a + b) / 2
        plein = not nom.isdigit() or int(nom) % 10 == 0
        # un trait par fente, long devant un nombre
        creux.append(boite(demi + 1, milieu - 0.4, h - p.chiffre[3], 4 if plein else 2, 0.8, p.chiffre[3] + 1))
        if plein:
            creux += nombre(p, nom, demi + 9, milieu)
    return piece - creux


def base_a_plat(p):
    return Pos(0, 0, p.fond) * base(p)


def plaque_nue(p, epaisseur):
    large, haut = p.plaque
    piece = boite(-large / 2, 0, 0, large, haut, epaisseur)
    return piece.chamfer(p.chanfrein_plaque, None, piece.edges().filter_by(Axis.X).group_by(Axis.Y)[0])


def porte_module(p):
    """À plat, face avant (côté module) sur le plateau, comme la table : les picots entrent par là. Trous symétriques."""
    e, r, k = p.porte_module, p.picot_tige[0] / 2 + p.jeu_tige, p.chanfrein_tige
    piece = plaque_nue(p, e)
    for trou in p.trous_module:
        x, y = ec30.trou(p, *trou)
        piece -= [cylindre(x, y, -1, r, e + 2), Pos(x, y, 0) * ec30.tronc(0, r + k, r, k)]
    return piece


def porte_aimant(p):
    """À plat, face gravée (arrière, côté aimant) vers le haut."""
    longueur, t, prof = p.repere
    z = p.porte_aimant - prof
    return plaque_nue(p, p.porte_aimant) - [boite(-longueur / 2, p.axe - t / 2, z, longueur, t, prof + 1),
                                          boite(-t / 2, p.axe - longueur / 2, z, t, longueur, prof + 1)]


def porte_module_pose(p, fente="A"):
    y = 0 if fente == "A" else -p.recul_b
    return Pos(0, y, 0) * DEBOUT * porte_module(p)


def porte_aimant_pose(p, distance):
    """Croix vers +Y : l'aimant s'y colle, derrière la plaque vue du module."""
    return Pos(0, p.circuit + distance - p.porte_aimant, 0) * Rot(0, 0, 180) * DEBOUT * porte_aimant(p)


def sur_porte_module(p, objet, fente="A"):
    """Place un volume de `commun.ec30`, posé sur la grille avec z vers l'extérieur, devant le porte-module."""
    y = 0 if fente == "A" else -p.recul_b
    return Pos(0, y, 0) * Rot(0, 0, 180) * DEBOUT * objet


def module_pose(p, fente="A", cables=False):
    return sur_porte_module(p, ec30.module(p, ec30.MODULES["aimant"], *p.trous_module[0], cables=cables), fente)
