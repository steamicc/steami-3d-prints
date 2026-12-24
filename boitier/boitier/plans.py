"""Plan coté de l'éprouvette et de ses capuchons."""

from boitier.capuchons import poses
from boitier.facade import eprouvette_facade
from commun.plans import Plan, coupe_xy, coupe_xz


def plan_eprouvette(p):
    plan = Plan()
    piece, capuchons = eprouvette_facade(p), poses(p)
    milieu = p.facade_dessous + 1
    haut = p.eprouvette_haut
    plan.titre(-30, haut + 38, "Éprouvette de la façade du boîtier (cotes en mm)")

    # trous de la façade, puis capuchons coupés à mi-épaisseur
    plan.titre(-30, haut + 28, "Façade, vue de l'avant")
    plan.contour(coupe_xy(piece, milieu))
    (cx, cy), long, bras, j = p.croix_gerber, *p.croix, p.croix_jeu
    plan.cote((cx - long / 2 - j, cy), (cx + long / 2 + j, cy), haut - cy + 8, "trou_croix")
    plan.diametre(p.menu_gerber, p.menu_diametre + 2 * p.bouton_jeu, 180, "trou_menu", decalage=30)
    (g, yg), (d, _) = p.trous_bas_gerber
    plan.cote((g, yg), (d, yg), -20, "pions")

    dx = 85
    plan.titre(dx - 30, haut + 28, "Capuchons, au niveau de la façade")
    for c in capuchons.values():
        plan.contour(coupe_xy(c, milieu), dx)
    plan.cote((cx - long / 2, cy), (cx + long / 2, cy), haut - cy + 8, "croix", dx)
    plan.cote((cx + long / 2, cy - bras / 2), (cx + long / 2, cy + bras / 2), 24, "croix_bras", dx)
    plan.diametre(p.menu_gerber, p.menu_diametre, 180, "menu", dx, decalage=30)
    (ax, ay), k = p.bouton_a_gerber, 0.5**0.5
    a, b = p.ab[0] / 2 * k, p.ab[1] / 2 * k
    plan.cote((ax - a, ay + a), (ax + a, ay - a), 12, "ab_longueur", dx)
    plan.cote((ax + a - b, ay - a - b), (ax + a + b, ay - a + b), -12, "ab_largeur", dx)

    # coupe par la croix et Menu, capuchons en place
    dy = -118
    plan.titre(-30, dy + 20, "Coupe par la croix et Menu, capuchons posés sur les boutons")
    y = p.menu_gerber[1]
    for forme in (piece, capuchons["croix"], capuchons["menu"]):
        plan.contour(coupe_xz(forme, y), 0, dy)
    plan.cote((-27, 0), (-27, p.facade_dessus), 8, "hauteur", 0, dy)
    plan.cote((27, p.facade_dessous), (27, p.facade_dessus), -8, "facade", 0, dy)
    return plan


PLANS = {"eprouvette-facade": plan_eprouvette}
