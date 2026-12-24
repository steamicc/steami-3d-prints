"""Plan coté de l'éprouvette : cotes à vérifier sur un tirage."""

from commun.ec30 import trou
from commun.plans import Plan, coupe_xy, coupe_xz
from etabli_jacdac import bloc, tiroir
from etabli_jacdac.parametres import EPROUVETTE


def plan_eprouvette(_):
    p = EPROUVETTE
    plan = Plan()
    piece, d = bloc.bloc(p), tiroir.tiroir(p)
    j, h = p.jeu_bloc, p.hauteur
    x0, x1, y1 = p.interieur
    a, b, c, e = p.tiroir_interieur
    bas, _, haut = p.z_tiroir

    plan.titre(0, p.profondeur + 26, "Éprouvette de l'établi (cotes en mm)")
    plan.titre(0, p.profondeur + 17, "Table, vue de dessus")
    plan.contour(coupe_xy(piece, -p.table_epaisseur / 2))
    plan.cote((j, j), (p.largeur - j, j), -20, "bloc_largeur")
    plan.cote((p.largeur - j, j), (p.largeur - j, p.profondeur - j), -10, "bloc_profondeur")
    (u, v), r = trou(p, 3, 2), p.picot_tige[0] / 2 + p.jeu_tige
    plan.cote((u - r, v), (u + r, v), 2.5, "trou_tige")
    plan.cote(p.pions_carte[1], p.pions_carte[0], -12, "pions_carte")

    dx = 105
    plan.titre(dx, p.profondeur + 17, "Coupe à mi-hauteur du tiroir")
    z = haut - p.bosse[2] / 2
    plan.contour(coupe_xy(piece, z), dx)
    plan.contour(coupe_xy(d, z), dx)
    plan.cote((a - p.tiroir_paroi, j), (b + p.tiroir_paroi, j), -10, "tiroir_largeur", dx)
    plan.cote((b, c), (b, e), -20, "tiroir_profondeur_interieure", dx)
    plan.cote((x0, y1), (x1, y1), 14, "logement_largeur", dx)

    dy = -40
    plan.titre(0, dy + 8, "Coupe en travers, tiroir en place")
    y = p.nervure_pas + 10
    for forme in (piece, d):
        plan.contour(coupe_xz(forme, y), 0, dy)
    plan.cote((j, -h), (j, 0), 8, "hauteur", 0, dy)
    plan.cote((p.largeur - j, bas), (p.largeur - j, haut), -8, "tiroir_hauteur", 0, dy)

    plan.titre(dx, dy + 8, "Clé, vue de bout")
    forme = coupe_xy(bloc.cle(p), -h / 2)
    boite = forme.bounding_box()
    plan.contour(forme, dx + 20, dy - 14)
    plan.cote((boite.min.X, boite.min.Y), (boite.max.X, boite.min.Y), -6, "cle_largeur", dx + 20, dy - 14)
    return plan


PLANS = {"eprouvette": plan_eprouvette}
