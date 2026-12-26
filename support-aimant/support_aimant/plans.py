"""Plans cotés de l'éprouvette du support du Magnet Sensor."""

from commun.ec30 import trou
from commun.plans import Plan, coupe_xy
from support_aimant import eprouvette as s


def plan_base(p):
    plan, piece = Plan(), s.base(p)
    boite = piece.bounding_box()
    x0, x1, y0, y1 = boite.min.X, boite.max.X, boite.min.Y, boite.max.Y
    plan.titre(x0, y1 + 24, "Base de l'éprouvette (cotes en mm)")
    plan.titre(x0, y1 + 15, "Coupe dans les fentes")
    plan.contour(coupe_xy(piece, p.fente_profondeur / 2))
    plan.cote((x0, y0), (x1, y0), -10, "largeur")
    plan.cote((x0, y0), (x0, y1), 22, "longueur")
    demi, j = p.plaque[0] / 2 + p.jeu_fente, p.jeu_fente
    f = {nom: (a - j, b + j) for nom, a, b in s.fentes(p)}
    plan.cote((-demi, y1), (demi, y1), 6, "fente_longueur")
    plan.cote((x1, f["A"][0]), (x1, f["A"][1]), -6, "fente_module")
    plan.cote((x1, f["60"][0]), (x1, f["60"][1]), -6, "fente_aimant")
    plan.cote((x0, f["A"][1]), (x0, f["10"][1]), 8, "a_vers_10")
    plan.cote((x0, f["10"][1]), (x0, f["60"][1]), 8, "10_vers_60")
    return plan


def plan_porte_module(p):
    plan, (large, haut) = Plan(), p.plaque
    plan.titre(-large / 2, haut + 18, "Porte-module (cotes en mm)")
    plan.contour(coupe_xy(s.porte_module(p), p.porte_module / 2))
    plan.cote((-large / 2, 0), (large / 2, 0), -10, "largeur")
    plan.cote((large / 2, 0), (large / 2, haut), -10, "hauteur")
    (x0, y0), (x1, y1) = trou(p, *p.trous_module[0]), trou(p, *p.trous_module[3])
    plan.cote((x0, y1), (x1, y1), 12, "trous_x")
    plan.cote((x0, y0), (x0, y1), 16, "trous_y")
    r = p.picot_tige[0] / 2 + p.jeu_tige
    plan.cote((x1 - r, y0), (x1 + r, y0), 6, "diametre_trou")
    return plan


PLANS = {"eprouvette-base": plan_base, "eprouvette-porte-module": plan_porte_module}
