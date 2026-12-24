"""Plan coté du plateau de carte."""

from commun.logement import gabarit
from commun.plans import Plan, coupe_xy, coupe_xz
from rangement_cartes import plateau


def demi_largeur_carte(p, y):
    """Abscisse du bord +X de la carte à l'ordonnée y (repère de la potence)."""
    points = [p.carte_point(q) for q in p.carte_contour]
    xs = [a[0] + (y - a[1]) / (b[1] - a[1]) * (b[0] - a[0])
          for a, b in zip(points, points[1:] + points[:1]) if (a[1] - y) * (b[1] - y) < 0]
    return max(xs)


def plan_plateau_carte(p):
    plan = Plan()
    piece = plateau.plateau_carte(p)
    (x0, y0), (x1, y1) = gabarit(p)
    e = p.support_epaisseur

    plan.contour(coupe_xy(piece, -0.8))
    # trous des pions, borgnes par le dessous : coupe à 1 mm du dessous ; pions de pile sur le dessus
    plan.contour(coupe_xy(piece, -e + 1))
    plan.titre(x0, y1 + 30, "Plateau de carte V1c : vue de dessus (cotes en mm)")
    plan.axe_optique()
    plan.cote((x0, y0), (x1, y0), -10, "plateau_largeur")
    plan.cote((x1, y0), (x1, y1), -18, "plateau_longueur")
    (a, b) = p.pions_pile
    plan.cote((a[0] - p.pion[0] / 2, a[1]), (a[0] + p.pion[0] / 2, a[1]), -4, "pion_pile")
    plan.cote((b[0], a[1]), a, y1 - a[1] + 8, "pions_pile_x")
    plan.cote((x0, b[1]), (x0, a[1]), 8, "pions_pile_y")
    longueur = p.jacdac_manchon + p.jeu_traverse
    bord = p.carte_point(p.carte_bbox[0])[0] - longueur
    yj = p.carte_point(p.jacdac_gerber[1])[1]
    wj = p.jacdac[1] / 2 + p.jeu_jacdac
    plan.cote((x0, yj - wj), (bord, yj - wj), -6, "traverse")
    plan.cote((bord + 6, yj - wj), (bord + 6, yj + wj), 4, "logement_jacdac")
    plan.cote((x0 + 6, yj - p.passage_cable / 2), (x0 + 6, yj + p.passage_cable / 2), -4, "passage_cable")

    # coupe dans le bout arrondi, à l'écart de Jacdac : rebord et paliers
    y, dy = 28, -115
    plan.contour(coupe_xz(piece, y), 0, dy)
    plan.titre(x0, dy + 14, f"Plateau de carte V1c : coupe en y = {y}")
    plan.cote((x0, -e), (x0, 0), 8, "plateau_epaisseur", 0, dy)
    xb = demi_largeur_carte(p, y) - 1
    plan.cote((xb, -p.pcb_epaisseur - p.plateau_rebord_epaisseur), (xb, -p.pcb_epaisseur), 8, "rebord_epaisseur", 0, dy)
    return plan


PLANS = {"plateau-carte": plan_plateau_carte}
