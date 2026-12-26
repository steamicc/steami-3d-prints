"""Plan coté du support de carte debout."""

from commun.plans import Plan, coupe_xy
from support_debout.support import support


def plan_support(p):
    plan, piece = Plan(), support(p)
    largeur, avant, arriere, _ = p.base
    x1, y0, y1 = largeur / 2, -avant, arriere
    plan.titre(-x1, y1 + 24, "Support debout (cotes en mm)")
    plan.titre(-x1, y1 + 15, "Coupe dans les rainures")
    milieu = p.rainure_hauteur / 2
    plan.contour(coupe_xy(piece, milieu))
    demi, j = p.carte_bbox_bas + p.jeu_carte, p.jeu_rainure
    plan.cote((-demi, 0), (demi, 0), -16, "rainures_largeur")
    plan.cote((p.joue_x, -j), (p.joue_x, p.pcb_epaisseur + j), -8, "rainure_epaisseur")
    plan.cote((-p.rainure_x, 0), (p.rainure_x, 0), -8, "ouverture")
    plan.cote((-p.joue_x, p.pcb_epaisseur + j), (-p.joue_x, p.plaque_y), 8, "place_des_composants")
    dx = largeur + 50
    plan.titre(dx - x1, y1 + 15, "Coupe dans la base")
    plan.contour(coupe_xy(piece, -0.3), dx)
    plan.cote((-x1, y0), (x1, y0), -10, "largeur", dx)
    plan.cote((-x1, y0), (-x1, y1), 10, "longueur", dx)
    plan.cote((x1, y0), (x1, p.capteur[1]), -10, "capteur_avant", dx)
    plan.cote((p.capteur[0], y0), (x1, y0), -20, "capteur_axe", dx)
    return plan


PLANS = {"support": plan_support}
