"""Format du logement du socle, commun au support de carte, aux plateaux de rangement et à la table Jacdac.

Une pièce à ce format se pose sur le banc photo ; avec les pions de pile, elle s'empile aussi sur un plateau.
"""

from build123d import Pos

from commun.formes import boite, cylindre, oblong


def verifier_creux(p):
    if p.support_epaisseur < p.z_creux + 2:
        raise ValueError("creux sous la carte trop profond pour le support")


def verifier_largeur(p):
    if max(c[0] for c in p.cuvette_coins) + p.jeu_carte + 2 > p.logement_x_max - p.jeu_support:
        raise ValueError("logement trop étroit pour la cuvette de la V1c")


def verifier_logement(p):
    """Vérifications d'une pièce au format du logement : lèvent ValueError."""
    verifier_creux(p)
    verifier_largeur(p)


def gabarit(p):
    """Encombrement d'un plateau dans le logement du socle : (x0, y0), (x1, y1)."""
    return ((-p.socle_xy[0] / 2, p.logement[0][1] + p.jeu_support),
            (p.logement_x_max - p.jeu_support, p.socle_xy[1] / 2))


def bloc(p):
    """Plaque pleine au gabarit, de l'épaisseur d'un plateau, dessus à z = 0."""
    (x0, y0), (x1, y1) = gabarit(p)
    e = p.support_epaisseur
    return boite(x0, y0, -e, x1 - x0, y1 - y0, e)


def trous_des_pions(p):
    """Pion 1 : trou rond ; pion 2 : boutonnière selon X ; borgnes par le dessous."""
    d, h = p.pion
    dt = d + 2 * p.jeu_pion
    (x1, y1), (x2, y2) = p.pions
    z = -p.support_epaisseur - 1
    rond = cylindre(x1, y1, z, dt / 2, h + 1.2)
    boutonniere = Pos(x2, y2, z) * oblong(2 * p.boutonniere, dt, h + 1.2)
    return rond + boutonniere


def pions_de_pile(p):
    """Deux pions sur le dessus, hors de la carte : ils placent le plateau du dessus et interdisent le demi-tour."""
    d, h = p.pion
    (x1, y1), (x2, y2) = p.pions_pile
    return cylindre(x1, y1, 0, d / 2, h) + cylindre(x2, y2, 0, d / 2, h)


def trous_de_pile(p):
    """Trous des pions de pile, borgnes par le dessous : rond, puis boutonnière selon X."""
    d = p.pion[0] + 2 * p.jeu_pion
    h = p.pion[1] + 1.2
    (x1, y1), (x2, y2) = p.pions_pile
    z = -p.support_epaisseur - 1
    return cylindre(x1, y1, z, d / 2, h) + Pos(x2, y2, z) * oblong(2 * p.boutonniere_pile, d, h)


def batterie_tunnel(p):
    """Tunnel du fil, depuis le creux sous la carte (support) jusqu'à la poche (socle)."""
    bp, b, t = p.batterie_position, p.batterie, p.tunnel
    return boite(10, bp[1] + b[1] / 2 + 1 - t[0] / 2, -p.z_creux, bp[0] - 10 + 1, t[0], t[1])
