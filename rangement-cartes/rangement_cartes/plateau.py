"""Plateau de rangement d'une carte V1c : se pose sur le socle du banc et s'empile au pas de son épaisseur."""

import math
from dataclasses import replace
from functools import lru_cache

from build123d import Axis, Kind, Polygon, Pos, Rectangle, Rot, chamfer, extrude, fillet, offset

from commun.carte import connecteurs_j3_j4, cuvette, repere_carte, repere_jacdac
from commun.formes import boite, cylindre, plaque
from commun.logement import (
    batterie_tunnel,
    bloc,
    gabarit,
    pions_de_pile,
    trous_de_pile,
    trous_des_pions,
    verifier_logement,
)

RECUL_JACDAC = 9  # la cuvette entaille le rebord sur 6 mm, il en fait 2,5


def params_plateau(p):
    """Variante pour les plateaux : J5 seul, sur le bord libre du banc (J6 et la pince SWD restent au support)."""
    return replace(p, usb_profondeur=p.plateau_usb_profondeur, jacdac_gerber=p.jacdac_gerber[1:])


def simplifier(points, tolerance=0.05):
    """Contour allégé (Douglas-Peucker) : la pente n'a pas besoin des 431 points du Gerber."""
    def reduire(q):
        (ax, ay), (bx, by) = q[0], q[-1]
        d = math.dist(q[0], q[-1]) or 1
        ecarts = [abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / d for x, y in q[1:-1]]
        if not ecarts or max(ecarts) <= tolerance:
            return [q[0], q[-1]]
        i = ecarts.index(max(ecarts)) + 1
        return reduire(q[:i + 1])[:-1] + reduire(q[i:])

    points = [tuple(q) for q in points]
    loin = max(range(len(points)), key=lambda i: math.dist(points[0], points[i]))
    return reduire(points[:loin + 1])[:-1] + reduire(points[loin:] + points[:1])[:-1]


def contour_sans_fentes(p):
    """Carte sans les fentes des ergots Jacdac ni les encoches du bout micro:bit (repère du Gerber).

    Le rebord et la pente y passent tout droit.
    """
    bord, bas = p.carte_bbox[1][0] - 0.2, p.carte_bbox[0][1]
    demi = p.jacdac[1] / 2 + p.jeu_jacdac
    points = [(x, y) for x, y in simplifier(p.carte_contour)
              if (abs(x) > bord or all(abs(y - ergot[1]) > demi for ergot in p.jacdac_gerber))
              and not (abs(x) < 23 and bas + 0.5 < y < bas + 1.5)]
    return Polygon(*points, align=None)


def ouverture(p):
    """Ouverture sous la carte. Sous le rebord d'appui, elle s'élargit à 45° jusqu'au contour de la carte, jeu compris."""
    simple = contour_sans_fentes(p)
    e, r = p.support_epaisseur, p.rebord
    haut = -p.pcb_epaisseur - p.plateau_rebord_epaisseur
    # logement du circuit, aux bords droits, puis passage entre les rebords
    volume = plaque(offset(simple, p.jeu_carte, kind=Kind.ARC), -p.pcb_epaisseur, p.pcb_epaisseur + 1)
    volume += plaque(offset(simple, -r, kind=Kind.ARC), -e - 1, e + 1 - p.pcb_epaisseur)
    # la pente finit au-dessus des composants de la carte du dessous, même au droit de son bord
    large, h = offset(simple, p.jeu_carte, kind=Kind.INTERSECTION), r + p.jeu_carte
    volume += Pos(0, 0, haut - h) * extrude(large, amount=h, taper=45)
    volume += plaque(large, -e - 1, haut - h + e + 1)
    return repere_carte(p, volume)


def passage_jacdac(p):
    """Passage du câble de J5, p venant de params_plateau : (matière de la traverse à ajouter, volume à retirer)."""
    e = p.support_epaisseur
    dessus, dessous = p.encoche_cable
    ergot, = p.jacdac_gerber
    longueur = p.jacdac_manchon + p.jeu_traverse  # au-delà du bord de la carte : le connecteur en sort à plat
    largeur, cable = p.jacdac[1] + 2 * p.jeu_jacdac, p.passage_cable
    # pleine hauteur : elle referme aussi la rainure de la cuvette, de part et d'autre du câble
    traverse = boite(longueur, -largeur / 2 - 1, -e, 100, largeur + 2, e)
    # connecteur : de part en part, depuis l'intérieur du rebord (sinon il en reste des éclats détachés)
    retrait = boite(-RECUL_JACDAC, -largeur / 2, -e - 1, longueur + RECUL_JACDAC, largeur, e + 2)
    retrait += boite(longueur - 1, -cable / 2, -dessus, 101, cable, dessus + 1)  # câble de cette carte
    retrait += boite(longueur - 1, -cable / 2, -e - 1, 101, cable, dessous + 1)  # câble de celle du dessous
    traverse, retrait = (repere_carte(p, repere_jacdac(p, ergot, v)) for v in (traverse, retrait))
    return traverse & bloc(p), retrait


def degagement_j6(p):
    """Dégagement des fentes de l'ergot J6, à hauteur du circuit : le rebord passe dessous."""
    largeur = p.jacdac[1] + 2 * p.jeu_jacdac
    return repere_carte(p, repere_jacdac(p, p.jacdac_gerber[0], boite(
        -RECUL_JACDAC, -largeur / 2, -p.pcb_epaisseur, RECUL_JACDAC + p.jeu_carte, largeur, p.pcb_epaisseur + 1)))


def poches_j3_j4(p):
    """Place de J3 et J4, ouverte jusqu'au-dessous : ni plafond ni éclat sous le rebord."""
    return connecteurs_j3_j4(p, jeu=p.jeu_j3_j4, dessous=p.support_epaisseur)


def couloir_usb(p, z, h, marge=0):
    """Couloir de la fiche USB-C, de sous la carte jusqu'au bord du plateau, de z à z + h."""
    return repere_carte(p, Rot(0, 0, p.usb_angle) * boite(
        -p.usb_largeur / 2 - marge, p.usb_rayon_depart, z, p.usb_largeur + 2 * marge, 200, h))


def degagement_usb(p):
    """Place de la fiche USB-C : rainure ouverte de part en part, sauf la traverse qui tient le bord +Y.

    Sous la traverse, un creux laisse passer la fiche de la carte du dessous.
    """
    e, y1 = p.support_epaisseur, gabarit(p)[1][1]
    ouvert = couloir_usb(p, -e - 1, e + 2) & boite(-200, -200, -e - 1, 400, 200 + y1 - p.traverse_usb, e + 2)
    return ouvert + couloir_usb(p, -e - 1, p.plateau_usb_degagement + 1)


def canal_batterie(p):
    """Passage du fil de batterie vers la poche du socle, ouvert par le dessus : sans plafond à imprimer."""
    x0, y0, z0 = batterie_tunnel(p).bounding_box().min
    return boite(x0, y0, z0, 100, p.tunnel[0], 1 - z0)


def ouvertures_des_pions(p):
    """Côté -Y, retire la peau de 0,2 mm qui séparait du bord les trous des pions du banc."""
    y0 = gabarit(p)[0][1]
    (x1, _), (x2, _) = p.pions
    volume = None
    for x, demi in ((x1, 0), (x2, p.boutonniere)):
        demi += p.ouverture_pion / 2
        place = boite(x - demi, y0 - 1, -p.support_epaisseur - 1, 2 * demi, 2, p.pion[1] + 1.2)
        volume = place if volume is None else volume + place
    return volume


def evidements(p):
    """Zones sans fonction, ouvertes de part en part : il reste une paroi d'épaisseur `paroi` autour de tout le reste.

    Le cœur est tracé avec un rayon de trop, puis élargi de ce rayon : les angles sont arrondis, et ce qui serait
    trop étroit reste plein.
    """
    e, r = p.support_epaisseur, p.evidement_rayon
    w = p.paroi + r
    (x0, y0), (x1, y1) = gabarit(p)
    face = Pos((x0 + x1) / 2, (y0 + y1) / 2) * Rectangle(x1 - x0 - 2 * w, y1 - y0 - 2 * w)
    # à garder : le tour de la carte, les pions et leurs trous
    zone = plaque(face, -e - 1, e + 2)
    zone -= repere_carte(p, plaque(offset(contour_sans_fentes(p), p.jeu_carte + w, kind=Kind.ARC), -e - 2, e + 4))
    rayon = p.pion[0] / 2 + p.jeu_pion + w
    for (x, y), jeu in zip((*p.pions, *p.pions_pile), (0, p.boutonniere, 0, p.boutonniere_pile)):
        zone -= boite(x - jeu, y - rayon, -e - 2, 2 * jeu or 0.1, 2 * rayon, e + 4)
        for sx in (-1, 1):
            zone -= cylindre(x + sx * jeu, y, -e - 2, rayon, e + 4)
    # à garder aussi : les bords de la rainure USB-C, du logement Jacdac et du canal de batterie
    zone -= couloir_usb(p, -e - 2, e + 4, w)
    largeur = p.jacdac[1] + 2 * (p.jeu_jacdac + w)
    zone -= repere_carte(p, repere_jacdac(p, p.jacdac_gerber[0], boite(-5, -largeur / 2, -e - 2, 100, largeur, e + 4)))
    y = canal_batterie(p).bounding_box().min.Y
    zone -= boite(0, y - w, -e - 2, 100, p.tunnel[0] + 2 * w, e + 4)
    volume = None
    for coeur in zone.solids():
        fond = coeur.faces().sort_by(Axis.Z)[0]
        contour = Pos(0, 0, -fond.center().Z) * fond
        # la face du dessous regarde vers le bas : on refait une face tournée vers le haut
        place = plaque(offset(-contour, r, kind=Kind.ARC), -e - 1, e + 2)
        volume = place if volume is None else volume + place
    return volume


def creux_etiquette(p):
    largeur, hauteur, profondeur = p.etiquette
    y1 = gabarit(p)[1][1]
    return boite(p.etiquette_x - largeur / 2, y1 - profondeur, -(p.support_epaisseur + hauteur) / 2,
                 largeur, profondeur + 1, hauteur)


def bloc_adouci(p):
    """Bloc aux coins arrondis, qui se décollent moins, et à l'arête du dessous chanfreinée contre le pied d'éléphant."""
    piece = fillet(bloc(p).edges().filter_by(Axis.Z), p.coin_rayon)
    return chamfer(piece.faces().sort_by(Axis.Z)[0].edges(), p.chanfrein_dessous)


@lru_cache(maxsize=4)  # environ 30 s de calcul
def plateau_carte(p):
    """Plateau d'une carte V1c, en place dans le logement du socle (dessus à z = 0)."""
    verifier_logement(p)
    j6 = degagement_j6(p)
    p = params_plateau(p)
    traverse, passage = passage_jacdac(p)
    piece = bloc_adouci(p) - cuvette(p, pince=False, grove=False, doigts=False) - ouverture(p) - poches_j3_j4(p) - canal_batterie(p)
    piece = piece + (traverse & bloc_adouci(p)) - passage - j6 - degagement_usb(p) - creux_etiquette(p) - evidements(p)
    return piece - trous_des_pions(p) - ouvertures_des_pions(p) - trous_de_pile(p) + pions_de_pile(p)


def plateau_carte_a_plat(p):
    """Plateau pour l'impression, dessous à z = 0."""
    return Pos(0, 0, p.support_epaisseur) * plateau_carte(p)


def eprouvette_jacdac_a_plat(p):
    """Essai rapide du côté J5 : logement du connecteur, traverse et bord de la carte."""
    e = p.support_epaisseur
    return Pos(0, 0, e) * (plateau_carte(p) & boite(-115, 0, -e - 1, 100, 30, e + 2))
