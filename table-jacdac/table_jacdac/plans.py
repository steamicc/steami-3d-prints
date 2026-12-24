"""Plan coté de la table Jacdac."""

from commun.logement import gabarit
from commun.plans import Plan, coupe_xy, coupe_xz
from table_jacdac import table


def plan_table_jacdac(p):
    plan = Plan()
    piece = table.table_jacdac(p)
    (x0, y0), (x1, y1) = gabarit(p)
    e, t = p.support_epaisseur, p.table_epaisseur

    plan.contour(coupe_xy(piece, -t / 2))
    plan.titre(x0, y1 + 30, "Table Jacdac : vue de dessus (cotes en mm)")
    plan.cote((x0, y0), (x1, y0), -10, "table_largeur")
    plan.cote((x1, y0), (x1, y1), -10, "table_longueur")
    (c, r) = p.grille
    coin, haut = table.trou(p, 0, 0), table.trou(p, c - 1, r - 1)
    plan.cote((coin[0], haut[1]), haut, y1 - haut[1] + 8, "grille_largeur")
    plan.cote(coin, (coin[0], haut[1]), coin[0] - x0 + 8, "grille_longueur")
    plan.cote(table.trou(p, 4, 5), table.trou(p, 5, 5), 5, "grille_pas")
    (x, y), d = table.trou(p, 7, 7), p.picot_tige[0] + 2 * p.jeu_tige
    plan.cote((x - d / 2, y), (x + d / 2, y), -2.5, "trou_tige")

    # jupe, bossages et trous des pions : coupe à 2 mm du dessous
    dx = x1 - x0 + 45
    plan.contour(coupe_xy(piece, -e + 2), dx)
    plan.titre(x0 + dx, y1 + 30, "Jupe et bossages : coupe à 2 mm du dessous")
    plan.cote((x0, y0 + 50), (x0 + p.jupe, y0 + 50), 4, "jupe", dx)

    # coupe dans une rangée de trous
    y, dy = table.trou(p, 0, 3)[1], -115
    plan.contour(coupe_xz(piece, y), 0, dy)
    plan.titre(x0, dy + 14, "Table Jacdac : coupe dans une rangée de trous")
    plan.cote((x0, -e), (x0, 0), 8, "hauteur", 0, dy)
    plan.cote((x1, -t), (x1, 0), -8, "table_epaisseur", 0, dy)
    return plan


PLANS = {"table-jacdac": plan_table_jacdac}
