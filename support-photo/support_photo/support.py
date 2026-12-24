"""Support V1c « banc » et gabarit d'essai de la cuvette."""

from build123d import Kind, Pos, offset

from commun.carte import carte_face, cuvette, repere_carte
from commun.formes import boite, plaque
from commun.logement import batterie_tunnel, trous_des_pions
from support_photo.verifications import verifier_potence


def support_v1c(p):
    """Plaque du logement portant la cuvette de la carte, posée sur les pions (dessus à z = 0)."""
    verifier_potence(p)
    x0 = -p.socle_xy[0] / 2
    y0 = p.logement[0][1] + p.jeu_support
    e = p.support_epaisseur
    plaque_logement = boite(x0, y0, -e, p.logement_x_max - p.jeu_support - x0, p.socle_xy[1] / 2 - y0, e)
    return plaque_logement - cuvette(p) - batterie_tunnel(p) - trous_des_pions(p)


def support_v1c_a_plat(p):
    """Support de la V1c pour l'impression, dessous à z = 0."""
    return Pos(0, 0, p.support_epaisseur) * support_v1c(p)


def gabarit_carte_a_plat(p):
    """Essai rapide de la cuvette : le support réduit à 6 mm autour de la carte, dessous à z = 0."""
    e = p.support_epaisseur
    contour = repere_carte(p, offset(carte_face(p), 6, kind=Kind.ARC))
    return Pos(0, 0, e) * (plaque(contour, -e, e) - cuvette(p))
