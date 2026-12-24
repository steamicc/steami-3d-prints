"""Support de l'écran de la V1c : disque et languette posés sur le circuit, logement de l'écran sur le dessus."""

import math

from build123d import Axis, Bezier, GeomType, Line, Polygon, Pos, Rot, ThreePointArc, fillet, make_face

from commun.formes import boite, cylindre, plaque


def miroir(points):
    return [(-x, y) for x, y in points]


def contour_face(p):
    largeur, bas, haut = p.languette
    x, r = largeur / 2, p.languette_coin
    xd, yd = p.raccord
    k = p.raccord_tangente / p.rayon  # tangente au disque, vers la languette
    courbe = [(x, haut), (x, haut + p.raccord_tangente), (xd + k * yd, yd - k * xd), (xd, yd)]
    e = r * (1 - math.sqrt(0.5))
    coin = [(x, bas + r), (x - e, bas + e), (x - r, bas)]
    aretes = [ThreePointArc((xd, yd), (0, p.rayon), (-xd, yd)), Line((x - r, bas), (r - x, bas))]
    for cote in (list, miroir):
        aretes += [Bezier(*cote(courbe)), Line(*cote([(x, haut), (x, bas + r)])), ThreePointArc(*cote(coin))]
    return make_face(aretes)


def logement_face(p):
    """Emprise de l'écran et de son col, ouverts par le dessus."""
    (cx, cy), (tx, ty) = p.col_centre, p.col_tangence
    a = math.atan2(ty - cy, tx - cx) % math.tau
    b = math.atan2(p.col_haut[1] - cy, p.col_haut[0] - cx) % math.tau
    milieu = cx + p.col_rayon * math.cos((a + b) / 2), cy + p.col_rayon * math.sin((a + b) / 2)
    aretes = [ThreePointArc((tx, ty), (0, p.ecran_rayon), (-tx, ty)), Line(p.col_bout, *miroir([p.col_bout]))]
    for cote in (list, miroir):
        aretes += [ThreePointArc(*cote([(tx, ty), milieu, p.col_haut])), Line(*cote([p.col_haut, p.col_bas])),
                   Line(*cote([p.col_bas, p.col_bout]))]
    return make_face(aretes)


def conge_du_fond(p):
    """Matière laissée au bout du passage de la nappe : un arrondi creux, pour ne pas plier la nappe à angle vif."""
    r, y, z = p.nappe_arrondi, p.col_bout[1], p.nappe_fond
    return boite(-20, y, z, 40, r, r) - Pos(0, y + r, z + r) * Rot(0, 90, 0) * cylindre(0, 0, -20, r, 40)


def support(p):
    h = p.epaisseur
    piece = plaque(contour_face(p), 0, h)
    piece = fillet(piece.edges().group_by(Axis.Z)[-1], p.arrondi)

    creux = cylindre(0, 0, 0, p.creux_rayon, p.ecran_fond)
    x, y = p.trous_avant
    for s in (1, -1):
        creux -= cylindre(s * x, y, 0, p.bossage_rayon, p.ecran_fond)
    piece -= creux

    conge = conge_du_fond(p)
    piece -= plaque(logement_face(p), p.ecran_fond, h) - conge
    x0, x1 = p.nappe_x
    (xh, yh), (xb, yb) = p.col_haut, p.col_bas
    y_bord = yb + (-x0 - xb) * (yh - yb) / (xh - xb)  # où le passage rencontre le bord droit du col
    nappe = Polygon((x0, p.col_bout[1] + 8), (x0, y_bord), (-xb, yb), *miroir([p.col_bout]),
                    (x1, p.col_bout[1]), (x1, p.col_bout[1] + 8), align=None)
    piece -= plaque(nappe, p.nappe_fond, 1) - conge
    bord = [e for e in piece.edges().filter_by(GeomType.CIRCLE)
            if abs(e.center().Z - p.nappe_fond) < 1e-6 and abs(e.radius - p.creux_rayon) < 1e-3]
    piece = fillet(bord, p.nappe_arrondi)

    for s in (1, -1):
        piece -= cylindre(s * x, y, 0, p.trou_rayon, p.ecran_fond)
        borgne = cylindre(s * p.trous_languette[0], p.trous_languette[1], 0, p.trou_rayon, p.trou_languette_fond)
        piece -= fillet(borgne.edges().group_by(Axis.Z)[-1], p.trou_languette_conge)
    return piece
