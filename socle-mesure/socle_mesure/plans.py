"""Plans cotés du socle de mesure et de l'écran anti-lueur."""

from commun.plans import Plan, coupe_xy
from socle_mesure.socle import panneau, socle


def plan_socle(p):
    plan, piece = Plan(), socle(p)
    _, x1, y0, y1 = p.cadre
    plan.titre(-x1, y1 + 34, "Socle de mesure (cotes en mm)")
    plan.titre(-x1, y1 + 24, "Coupe dans le cadre")
    plan.contour(coupe_xy(piece, p.z_table + 2))
    xp = p.pieds_x
    plan.cote((-xp, y0), (xp, y0), -12, "largeur")
    plan.cote((-xp, y0), (-xp, y1), 12, "longueur")
    dx = 170
    plan.titre(dx - x1, y1 + 24, "Coupe au milieu du circuit")
    plan.contour(coupe_xy(piece, -p.pcb_epaisseur / 2), dx)
    bas = p.carte_bbox[0][1] - p.jeu_carte
    x = 25.8 + p.jeu_carte
    plan.cote((-x, -57), (x, -57), -25, "logement_micro_bit", dx)
    plan.cote((p.appui_arriere[2], bas), (p.appui_arriere[2], p.appui_arriere[0]), -24, "butee_avant_appui_arriere", dx)
    dx = 340
    plan.titre(dx - x1, y1 + 24, "Coupe dans les logements du panneau")
    plan.contour(coupe_xy(piece, p.panneau_z[0] - 1), dx)
    xa, demi, j = p.panneau_x - p.jeu_panneau, p.languette[0] / 2 + p.jeu_panneau, p.jeu_panneau
    yb = p.languettes_y[1]
    plan.cote((xa, yb + demi), (xa + p.panneau_epaisseur + 2 * j, yb + demi), 12, "logement_epaisseur", dx)
    plan.cote((p.cadre[1], yb - demi), (p.cadre[1], yb + demi), -10, "logement_largeur", dx)
    plan.cote((p.cadre[1], p.languettes_y[0] - demi), (p.cadre[1], yb - demi), -20, "logements_entraxe", dx)
    return plan


def plan_panneau(p):
    plan = Plan()
    (y0, y1), (z0, z1) = p.panneau_y, p.panneau_z
    plan.titre(y0, z1 + 24, "Écran anti-lueur (cotes en mm)")
    plan.contour(coupe_xy(panneau(p), p.panneau_epaisseur / 2))
    plan.cote((y0, z1), (y1, z1), 10, "longueur")
    plan.cote((y0, z0), (y0, z1), 10, "hauteur")
    large, long = p.languette
    a, b = p.languettes_y
    plan.cote((a - large / 2, z0 - long), (b - large / 2, z0 - long), -14, "languettes_entraxe")
    plan.cote((b - large / 2, z0 - long), (b + large / 2, z0 - long), -6, "languette_largeur")
    plan.cote((b + large / 2, z0 - long), (b + large / 2, z0), -8, "languette_longueur")
    plan.cote((-p.encoche[0] / 2, p.encoche[1]), (p.encoche[0] / 2, p.encoche[1]), 8, "encoche")
    return plan


PLANS = {"socle": plan_socle, "ecran-anti-lueur": plan_panneau}
