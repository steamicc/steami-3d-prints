"""Façade du boîtier. Pour l'instant : l'éprouvette, le bas de la façade avec ses quatre appuis sur la carte."""

from build123d import Kind, Pos, Rot, loft, offset

from boitier.capuchons import emplacements
from commun.carte import carte_face
from commun.formes import boite, cylindre, plaque


def trou(p, contour, jeu):
    """Trou de la façade, évasé vers l'avant."""
    percage = plaque(contour(p, jeu), p.facade_dessous - 1, p.facade_epaisseur + 1)
    e = p.chanfrein_trou
    evase = loft([Pos(0, 0, p.facade_dessus - e) * contour(p, jeu), Pos(0, 0, p.facade_dessus) * contour(p, jeu + e)])
    return percage + evase


def trous(p):
    volume = None
    for contour, centre, angle, jeu in emplacements(p).values():
        t = Pos(*centre, 0) * Rot(0, 0, angle) * trou(p, contour, jeu)
        volume = t if volume is None else volume + t
    for centre, d in ((p.led_rgb_gerber, p.trou_led_rgb), (p.led_dap_com_gerber, p.trou_led_dap_com)):
        volume += cylindre(*centre, p.facade_dessous - 1, d / 2, p.facade_epaisseur + 2)
    return volume


def eprouvette_facade(p):
    """Bas de la façade, à sa place sur la carte."""
    face = carte_face(p)
    interieur = offset(face, p.jeu_contour, kind=Kind.ARC)
    exterieur = offset(face, p.jeu_contour + p.paroi, kind=Kind.ARC)
    h = p.facade_dessous
    piece = plaque(exterieur, 0, p.facade_dessus) - plaque(interieur, 0, h)
    piece &= boite(-100, -100, -10, 200, 100 + p.eprouvette_haut, 50)
    x, y, r = p.colonne
    for s in (1, -1):
        piece += cylindre(s * x, y, 0, r, h + 0.5)
    for centre in p.trous_bas_gerber:
        piece += cylindre(*centre, 0, p.pion_epaule / 2, h + 0.5)
        piece += cylindre(*centre, -p.pcb_epaisseur, p.pion_diametre / 2, p.pcb_epaisseur)
    piece -= trous(p)
    # gorges des élastiques qui serrent la carte, sur les deux côtés
    largeur, profondeur = p.gorge
    coeur = plaque(offset(face, p.jeu_contour + p.paroi - profondeur, kind=Kind.ARC), -1, 20)
    for y in p.gorges:
        piece -= boite(-50, y - largeur / 2, -1, 100, largeur, 20) - coeur
    return piece


def eprouvette_facade_a_plat(p):
    return Pos(0, 0, p.facade_dessus) * Rot(180, 0, 0) * eprouvette_facade(p)
