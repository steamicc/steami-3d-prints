"""Bloc de l'établi : table percée sur trois parois, glissière du tiroir, joints en queue d'aronde, pieds de pile."""

import math
from dataclasses import replace

from build123d import Align, Axis, Cone, Polygon, Pos, Rot, chamfer, extrude, fillet

from commun import ec30
from commun.formes import boite, cylindre, plaque

TAN30 = math.tan(math.radians(30))


def prisme_y(points, y0, y1):
    """Contour (x, z) extrudé selon Y, de y0 à y1."""
    return Pos(0, y1, 0) * Rot(90, 0, 0) * extrude(Polygon(*points, align=None), amount=y1 - y0)


def bosse(p, x, y, sens, z0, z1):
    """Bosse du cran sur une paroi en x, saillante du côté `sens`, aux flancs en pente douce."""
    h, longueur, _ = p.bosse
    a, c = longueur / 2, longueur / 6
    points = [(x - 0.2 * sens, y - a), (x, y - a), (x + h * sens, y - c), (x + h * sens, y + c), (x, y + a), (x - 0.2 * sens, y + a)]
    return plaque(Polygon(*points[::sens], align=None), z0, z1 - z0)


def rebords(p):
    """Glissière : un rebord en bas de chaque paroi latérale, dont le dessus à 45° porte le tiroir."""
    x0, x1, y1 = p.interieur
    s, e = p.glissiere
    z = -p.hauteur
    profil = [(-1, z), (s, z), (s, z + e), (0, z + e + s), (-1, z + e + s)]
    gauche = prisme_y([(x0 + x, h) for x, h in profil], p.jeu_bloc, y1 + 1)
    return gauche + prisme_y([(x1 - x, h) for x, h in reversed(profil)], p.jeu_bloc, y1 + 1)


def nervures(p):
    """Sous la table, entre deux rangées de trous ; la première borde l'ouverture du tiroir."""
    x0, x1, y1 = p.interieur
    e, h = p.nervure
    positions = [p.jeu_bloc] + [k * p.nervure_pas - e / 2 for k in range(1, math.ceil((y1 - e) / p.nervure_pas))]
    return [boite(x0 - 1, y, -p.table_epaisseur - h, x1 - x0 + 2, e, h + 1) for y in positions]


def rainure_queue(p):
    """Rainure en queue d'aronde dans la face x = 0, matière du côté +X, ouverte par le dessous."""
    demi, prof = p.queue[0] / 2, p.queue[1]
    f, g = demi - TAN30, demi + prof * TAN30
    z = -p.table_epaisseur - p.nervure[1]
    return plaque(Polygon((-1, -f), (prof, -g), (prof, g), (-1, f), align=None), -p.hauteur - 1, z + p.hauteur + 1)


def rainures_queue(p):
    forme, j = rainure_queue(p), p.jeu_bloc
    volumes = [Pos(j, y, 0) * forme for y in p.queues_cote]
    volumes += [Pos(p.largeur - j, y, 0) * Rot(0, 0, 180) * forme for y in p.queues_cote]
    return volumes + [Pos(x, p.profondeur - j, 0) * Rot(0, 0, -90) * forme for x in p.queues_arriere]


def cle(p):
    """Double queue d'aronde, debout, à cheval sur un joint en x = 0. Pointes rognées : pied d'éléphant une fois couchée."""
    prof = p.jeu_bloc + p.queue[1] - p.jeu_cle

    def demi(x):
        return p.queue[0] / 2 - p.jeu_cle + (x - p.jeu_bloc) * TAN30

    quart = [(0, demi(0)), (prof - 0.4, demi(prof - 0.4)), (prof, demi(prof) - 0.6)]
    droite = quart + [(x, -y) for x, y in reversed(quart)]
    points = droite + [(-x, -y) for x, y in quart[1:]] + [(-x, y) for x, y in reversed(quart[1:])]
    bas, haut = -p.hauteur + 0.5, -p.table_epaisseur - p.nervure[1] - 0.5
    piece = plaque(Polygon(*points[::-1], align=None), bas, haut - bas)
    # arêtes de serrage, sur les flancs du côté -X seulement : la clé reste dans ce bloc quand on lève l'autre
    saillie, longueur = p.cle_serrage
    x, r = p.jeu_bloc + p.queue[1] / 2, 0.6
    cote = demi(x) + (saillie - r) / math.cos(math.radians(30))
    return piece + [cylindre(-x, s * cote, (bas + haut - longueur) / 2, r, longueur) for s in (1, -1)]


def cle_a_plat(p):
    piece = Rot(0, 90, 0) * cle(p)
    return Pos(0, 0, -piece.bounding_box().min.Z) * piece


def cles_posees(p):
    """Clés du joint de droite, puis du joint arrière."""
    forme = cle(p)
    return [Pos(p.largeur, y, 0) * forme for y in p.queues_cote] + [
        Pos(x, p.profondeur, 0) * Rot(0, 0, 90) * forme for x in p.queues_arriere]


def pieds(p):
    """Quatre pieds coniques, à l'aplomb des trous de coin : ils calent le bloc dans la grille de celui du dessous."""
    haut, bas, h = p.pied
    cone = Cone(bas / 2, haut / 2, h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    c, r = p.grille[0] - 1, p.grille[1] - 1
    return [Pos(*ec30.trou(p, i, k), -p.hauteur - h) * cone for i in (0, c) for k in (0, r)]


def trous(p):
    """Trous de tige, chanfreinés dessus, et trou de plus pour le second pion du plateau de carte.

    Ce trou est à 5 de ses voisins : eux n'ont pas de chanfrein, les entrées se toucheraient.
    """
    r, k, h = p.picot_tige[0] / 2 + p.jeu_tige, p.chanfrein_tige, p.table_epaisseur
    plus = p.pions_carte[1]
    centres = [ec30.trou(p, c, g) for c in range(p.grille[0]) for g in range(p.grille[1])] + [plus]
    evases = [q for q in centres if q == plus or math.dist(q, plus) > p.grille_pas / 2]
    return [cylindre(x, y, -h, r, h + 1) for x, y in centres] + [Pos(x, y, 0) * ec30.tronc(-k, r, r + k, k) for x, y in evases]


def bloc(p):
    """Bloc en place, dessus à z = 0, tiroir ouvert vers -Y."""
    j, h = p.jeu_bloc, p.hauteur
    x0, x1, y1 = p.interieur
    piece = fillet(boite(j, j, -h, p.largeur - 2 * j, p.profondeur - 2 * j, h).edges().filter_by(Axis.Z), p.coin)
    piece = chamfer(piece.faces().sort_by(Axis.Z)[-1].edges(), p.chanfrein_dessus)
    dehors = piece
    piece -= boite(x0, -1, -h - 1, x1 - x0, y1 + 1, h + 1 - p.table_epaisseur)
    _, _, haut = p.z_tiroir
    crans = [bosse(p, x, p.cran_y, s, haut - p.bosse[2], -p.table_epaisseur + 0.5) for x, s in ((x0, 1), (x1, -1))]
    piece += [forme & dehors for forme in (rebords(p), *nervures(p), *crans)]
    return piece - rainures_queue(p) - trous(p) + pieds(p)


def bloc_a_plat(p):
    """Bloc pour l'impression : retourné, le dessus sur le plateau d'impression."""
    return Rot(180, 0, 0) * bloc(p)


def pion_carte_debout(p):
    """Pion amovible du plateau de carte : tige des picots, cône qui s'arrête dans l'entrée du trou, pion."""
    p = replace(p, serrage_tige=p.pion_serrage)
    r, k, h = p.picot_tige[0] / 2 + p.jeu_tige, p.chanfrein_tige, p.picot_tige[1]
    d, hp = p.pion_carte
    pointe = 0.5
    tige = ec30.tige(replace(p, picot_tige=(p.picot_tige[0], h - k)))
    corps = tige + ec30.tronc(h - k, r + p.serrage_tige, r + k, k) + cylindre(0, 0, h, d / 2, hp - pointe)
    corps += ec30.tronc(h + hp - pointe, d / 2, d / 2 - pointe, pointe)
    return ec30.fendre(replace(p, picot_fente=p.pion_fente), corps)


def pion_carte_a_plat(p):
    return ec30.coucher(p, pion_carte_debout(p))
