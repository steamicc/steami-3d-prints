"""Socle de mesure : cadre ouvert, quatre appuis sous le bord de la carte, attache du câble USB."""

from build123d import Axis, Kind, Polygon, Pos, Rot, extrude, offset

from commun.carte import carte_face
from commun.formes import boite, plaque

DEBOUT = Rot(0, 0, 90) * Rot(90, 0, 0)  # (x, y, épaisseur) du dessin -> (Y, Z, X) de la pièce


def cadre(p):
    x0, x1, y0, y1 = p.cadre
    largeur, h = p.cadre_section
    piece = None
    for y in (y0, y1 - largeur):
        t = boite(-p.pieds_x, y, p.z_table, 2 * p.pieds_x, largeur, h)
        piece = t if piece is None else piece + t
    # la traverse des appuis arrière s'arrête aux poteaux : le centre reste vide, Reset accessible
    ya, yb, xa = p.appui_arriere
    for s in (1, -1):
        piece += boite(x0 if s > 0 else -x1, y0, p.z_table, x1 - x0, y1 - y0, h)
        piece += boite(xa - 1 if s > 0 else -x0 - 1, ya, p.z_table, x0 - xa + 2, yb - ya, h)
    return piece


def bec(p, x):
    """Bec au-dessus du bord micro:bit : dessous à 45°, il s'imprime sans support et guide la carte inclinée."""
    avance, largeur, jeu, bout = p.bec
    mur = p.carte_bbox[0][1] - p.jeu_carte
    y0 = p.cadre[2]
    portee = avance + p.jeu_carte
    profil = Polygon((y0, 0), (mur, 0), (mur, jeu), (mur + portee, jeu + portee), (mur + portee, jeu + portee + bout),
                     (y0, jeu + portee + bout), align=None)
    return Pos(x - largeur / 2, 0, 0) * DEBOUT * extrude(profil, amount=largeur)


def appuis(p):
    face, zt = carte_face(p), p.z_table
    haut = p.butee - zt
    x0, x1, y1 = p.appui_avant
    ya, yb, xa = p.appui_arriere
    avant = arriere = None
    for s in (1, -1):
        a = boite(x0 if s > 0 else -x1, p.cadre[2], zt, x1 - x0, y1 - p.cadre[2], haut)
        b = boite(20 if s > 0 else -xa, ya, zt, xa - 20, yb - ya, haut)
        avant = a if avant is None else avant + a
        arriere = b if arriere is None else arriere + b
    # sous la carte, l'appui arrière ne porte que sur le bord : les composants du dessous restent libres
    arriere -= plaque(offset(face, -p.rebord, kind=Kind.ARC), zt - 1, haut + 2)
    logement = plaque(offset(face, p.jeu_carte, kind=Kind.ARC), -p.pcb_epaisseur, p.pcb_epaisseur + p.butee + 1)
    piece = avant + arriere - logement
    for s in (1, -1):
        piece += bec(p, s * (x0 + p.bec[1] / 2))
    return piece


def attache(p):
    longueur, largeur = p.attache
    tunnel, h, dessus = p.attache_tunnel
    haut, zt, g = p.attache_dessus, p.z_table, p.attache_gorge
    bloc = boite(-largeur / 2, -longueur / 2, zt, largeur, longueur, haut - zt)
    bloc -= boite(-largeur / 2 - 1, -tunnel / 2, haut - g - dessus - h, largeur + 2, tunnel, h)
    gorge = Polygon((-2 * g, 0), (0, -g), (2 * g, 0), (2 * g, 1), (-2 * g, 1), align=None)
    bloc -= Pos(0, longueur / 2 + 1, haut) * Rot(90, 0, 0) * extrude(gorge, amount=longueur + 2)
    return Pos(*p.attache_centre, 0) * Rot(0, 0, p.usb_angle) * bloc


def logements_panneau(p):
    """Tours des languettes, puis leurs creux, des deux côtés."""
    x0, x1 = p.cadre[:2]
    j, (large, long) = p.jeu_panneau, p.languette
    zh, e = p.panneau_z[0], p.panneau_epaisseur
    tours = creux = None
    for s in (1, -1):
        for y in p.languettes_y:
            d = large / 2 + p.logement_paroi
            t = boite(x0 if s > 0 else -x1, y - d, p.z_table, x1 - x0, 2 * d, zh - p.z_table)
            xa = p.panneau_x - j if s > 0 else -p.panneau_x - e - j
            c = boite(xa, y - large / 2 - j, zh - long - 0.5, e + 2 * j, large + 2 * j, long + 1)
            tours = t if tours is None else tours + t
            creux = c if creux is None else creux + c
    return tours, creux


def socle(p):
    tours, creux = logements_panneau(p)
    piece = cadre(p) + appuis(p) + attache(p) + tours - creux
    return piece.clean()


def socle_a_plat(p):
    return Pos(0, 0, -p.z_table) * socle(p)


def panneau(p):
    """Écran anti-lueur, dessiné à plat : X selon la longueur (y de la carte), Y selon la hauteur."""
    (y0, y1), (z0, z1), e = p.panneau_y, p.panneau_z, p.panneau_epaisseur
    largeur, haut = p.encoche
    piece = boite(y0, z0, 0, y1 - y0, z1 - z0, e)
    piece -= boite(-largeur / 2, z0 - 1, -1, largeur, haut - z0 + 1, e + 2)
    large, long = p.languette
    for y in p.languettes_y:
        t = boite(y - large / 2, z0 - long, 0, large, long + 1, e)
        t = t.chamfer(0.6, None, t.edges().group_by(Axis.Y)[0])  # entrée facile
        piece += t
    return piece.clean()


def panneau_pose(p, cote=1):
    """Panneau enfiché : à droite (1) ou à gauche (-1) de la carte."""
    x = p.panneau_x if cote > 0 else -p.panneau_x - p.panneau_epaisseur
    return Pos(x, 0, 0) * DEBOUT * panneau(p)
