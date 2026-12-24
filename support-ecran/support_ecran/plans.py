"""Plan coté du support de l'écran."""

from commun.plans import Plan, coupe_xy, coupe_xz
from support_ecran.support import support


def plan_support_ecran(p):
    plan = Plan()
    piece = support(p)
    largeur, bas, _ = p.languette
    r, x = p.rayon, largeur / 2
    (xa, ya), (xl, yl) = p.trous_avant, p.trous_languette

    # vue de dessus : logement de l'écran, puis dessous : creux et trous
    plan.contour(coupe_xy(piece, p.ecran_fond + 0.5))
    plan.titre(-r, r + 26, "Logement de l'écran")
    plan.titre(-r, r + 36, "Support de l'écran de la V1c (cotes en mm)")
    plan.cote((-r, 0), (r, 0), r + 14, "largeur")
    plan.cote((r, bas), (r, r), -10, "longueur")
    plan.diametre((0, 0), 2 * p.ecran_rayon, 180, "logement_ecran")
    dx = 80
    plan.contour(coupe_xy(piece, 1), dx)
    plan.titre(dx - r, r + 26, "Coupe à 1 mm du circuit")
    plan.cote((-xa, ya), (xa, ya), r - ya + 8, "trous_avant_x", dx)
    plan.cote((-xl, yl), (xl, yl), bas - yl - 8, "trous_languette_x", dx)
    plan.cote((x, yl), (x, ya), -18, "trous_y", dx)
    plan.diametre((0, 0), 2 * p.creux_rayon, 180, "creux", dx, decalage=p.rayon + 15)
    plan.cote((-xl, yl - p.trou_rayon), (-xl, yl + p.trou_rayon), 9, "trou_diametre", dx)

    dy = -55
    plan.contour(coupe_xz(piece, 0), 0, dy)
    plan.titre(-r, dy + 14, "Coupe en y = 0")
    plan.cote((-r, 0), (-r, p.epaisseur), 8, "epaisseur", 0, dy)
    plan.cote((r, 0), (r, p.ecran_fond), -8, "fond_ecran", 0, dy)
    return plan


PLANS = {"support-ecran": plan_support_ecran}
