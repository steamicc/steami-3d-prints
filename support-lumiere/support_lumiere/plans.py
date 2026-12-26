"""Plan coté du support du Light Sensor."""

from build123d import Plane, Pos, Rot, section

from commun.ec30 import trou
from commun.plans import Plan, coupe_xy
from support_lumiere.support import support


def coupe_yz(piece, x):
    """Coupe dans le plan x, dessinée avec (y, z) -> (x, y)."""
    droit = Rot(-90, 0, 0) * Rot(0, 0, -90) * Pos(-x, 0, 0) * piece
    return section(droit, Plane.XY)


def plan_support(p):
    plan, piece = Plan(), support(p)
    lx, ly = p.pont[0] / 2, p.pont[1] / 2
    a, b = p.fente
    demi = p.bande[0] / 2 + p.jeu_bande
    plan.titre(-lx, ly + 32, "Support du Light Sensor (cotes en mm)")
    plan.titre(-lx, ly + 22, "Coupe dans la face percée")
    z = -1
    plan.contour(coupe_xy(piece, z))
    bord = -ly
    plan.cote((-lx, bord), (lx, bord), -22, "longueur")
    (x0, y0), (x1, _) = trou(p, *p.trous_module[0]), trou(p, *p.trous_module[1])
    plan.cote((x0, y0), (x1, y0), -22, "trous_module")
    (x2, y2), (x3, _) = trou(p, *p.trous_feuille[2]), trou(p, *p.trous_feuille[3])
    plan.cote((x2, y2), (x3, y2), 12, "trous_feuille")
    (x4, y4), r = trou(p, *p.trous_module[3]), p.picot_tige[0] / 2 + p.jeu_tige
    plan.cote((x4 - r, y4), (x4 + r, y4), -8, "diametre_trou")
    plan.cote((lx, -demi), (lx, demi), -8, "fente_longueur")
    plan.cote((b, demi), (lx, demi), 8, "bord_a_fente")
    dx = 130
    plan.titre(dx - ly, ly + 22, "Coupe dans les pieds")
    plan.contour(coupe_yz(piece, 30), dx)
    plan.cote((-ly, 0), (ly, 0), 8, "largeur", dx)
    plan.cote((ly, -p.hauteur), (ly, 0), -10, "hauteur", dx)
    pied = piece.vertices().filter_by(lambda v: abs(v.Z + p.hauteur) < 1e-6)
    plan.cote((min(v.Y for v in pied), -p.hauteur), (ly, -p.hauteur), -10, "pieds", dx)
    return plan


PLANS = {"support": plan_support}
