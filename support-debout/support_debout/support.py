"""Support de carte debout : une base, deux rainures pour le bout micro:bit, une plaque d'appui derrière les boutons."""

from build123d import Axis, Polygon, Pos, Rot, extrude

from commun.formes import boite

DEBOUT = Rot(0, 0, 90) * Rot(90, 0, 0)  # (x, y, épaisseur) du dessin -> (Y, Z, X) de la pièce


def dresser(p, objet):
    """Place un objet du repère du Gerber (z = 0 sur le dessus du circuit) sur la carte debout."""
    return Pos(0, 0, -p.carte_bbox[0][1]) * Rot(90, 0, 0) * objet


def profil_yz(points, x, epaisseur):
    """Prisme d'axe X, de x à x + épaisseur, de section donnée en (y, z)."""
    return Pos(x, 0, 0) * DEBOUT * extrude(Polygon(*points, align=None), amount=epaisseur)


def base(p):
    largeur, avant, arriere, e = p.base
    piece = boite(-largeur / 2, -avant, -e, largeur, avant + arriere, e)
    return piece.fillet(p.base_coin, piece.edges().filter_by(Axis.Z))


def montants(p):
    """Deux joues, puis la plaque qui les relie derrière la carte et ses nervures."""
    ep, h = p.plaque
    y0, y1 = -p.jeu_rainure - p.levre, p.plaque_y + ep
    piece = boite(-p.joue_x, p.plaque_y, -1, 2 * p.joue_x, ep, h + 1)
    e, long = p.nervure
    for s in (1, -1):
        piece += boite(p.rainure_x if s > 0 else -p.joue_x, y0, -1, p.joue_x - p.rainure_x, y1 - y0, p.rainure_hauteur + 1)
        piece += profil_yz([(y1 - 1, -1), (y1 + long, -1), (y1 + long, 0), (y1, h), (y1 - 1, h)],
                           p.joue_x - e if s > 0 else -p.joue_x, e)
    return piece


def rainures(p):
    """Passage du circuit, évasé vers le haut."""
    j, k, h, demi = p.jeu_rainure, p.entree, p.rainure_hauteur, p.carte_bbox_bas + p.jeu_carte
    ya, yb = -j, p.pcb_epaisseur + j
    volume = boite(-demi, ya, 0, 2 * demi, yb - ya, h + 1)
    return volume + profil_yz([(ya, h - k), (yb, h - k), (yb + k + 1, h + 1), (ya - k - 1, h + 1)], -demi, 2 * demi)


def attache(p):
    largeur, longueur = p.attache
    tunnel, h, dessus = p.attache_tunnel
    y0 = p.base[2] - longueur - 2
    bloc = boite(-largeur / 2, y0, -1, largeur, longueur, 1 + h + dessus)
    return bloc - boite(-largeur / 2 - 1, y0 + (longueur - tunnel) / 2, 0, largeur + 2, tunnel, h)


def traits(p):
    """Traits gravés : en travers, le plan du capteur ; devant, son axe."""
    (largeur, avant, *_), (t, prof), (x, y, _) = p.base, p.trait, p.capteur
    volume = boite(x - t / 2, -avant - 1, -prof, t, avant + 1 - p.levre - 2, prof + 1)
    for s in (1, -1):
        volume += boite(p.joue_x + 1 if s > 0 else -largeur / 2 - 1, y - t / 2, -prof, largeur / 2 - p.joue_x, t, prof + 1)
        # sur le chant, pour viser un ruban posé contre la base
        volume += boite(s * largeur / 2 - prof, y - t / 2, -p.base[3] - 1, 2 * prof, t, p.base[3] + 2)
    return volume


def support(p):
    return (base(p) + (montants(p) - rainures(p)) + attache(p) - traits(p)).clean()


def support_a_plat(p):
    return Pos(0, 0, p.base[3]) * support(p)
