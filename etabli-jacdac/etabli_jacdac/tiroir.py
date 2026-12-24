"""Tiroir de l'établi et ses cloisons amovibles."""

from build123d import Axis, Plane, Polygon, Pos, Rot, extrude, fillet

from commun.formes import boite
from etabli_jacdac.bloc import bosse, prisme_y


def colonnes(p):
    """x des rainures des cloisons courtes, au pas de 10, centrées dans le tiroir."""
    x0, x1, _, _ = p.tiroir_interieur
    milieu, n = (x0 + x1) / 2, int((x1 - x0) / 2 - 6) // 10
    return [milieu + 10 * k for k in range(-n, n + 1)]


def rangees(p):
    """y des rainures des cloisons longues, au pas de 10 ; symétriques d'avant en arrière."""
    _, _, y0, y1 = p.tiroir_interieur
    return [y0 + 8.5 + 10 * k for k in range(round((y1 - y0 - 17) / 10) + 1)]


def tiroir(p):
    """Tiroir en place, fermé."""
    x0, x1, y0, y1 = p.tiroir_interieur
    bas, fond, haut = p.z_tiroir
    e, c = p.tiroir_paroi, p.tiroir_conge
    g, d, avant, arriere = x0 - e, x1 + e, p.jeu_bloc, y1 + e
    piece = fillet(boite(g, avant, bas, d - g, arriere - avant, haut - bas).edges().filter_by(Axis.Z), 1)
    # biseau posé sur la glissière
    b = sum(p.glissiere) - p.jeu_tiroir - p.garde
    piece -= prisme_y([(g - 1, bas - 1), (g + b + 1, bas - 1), (g - 1, bas + b + 1)], avant - 1, arriere + 1)
    piece -= prisme_y([(d + 1, bas - 1), (d + 1, bas + b + 1), (d - b - 1, bas - 1)], avant - 1, arriere + 1)
    piece -= prisme_y([(x0 + c, fond), (x1 - c, fond), (x1, fond + c), (x1, haut + 1), (x0, haut + 1), (x0, fond + c)], y0, y1)
    # prise de la façade, aux coins à 45°
    w, h = p.prise
    m, k = (x0 + x1) / 2, h / 3
    piece -= prisme_y([(m - w / 2 + k, haut - h), (m + w / 2 - k, haut - h), (m + w / 2, haut - h + k), (m + w / 2, haut + 1),
                       (m - w / 2, haut + 1), (m - w / 2, haut - h + k)], avant - 1, y0 + 0.01)
    # rainures des cloisons
    r, jeu = p.rainure_cloison, p.jeu_cloison
    l1, l2 = p.cloison_longue + 2 * jeu, p.cloison_courte + 2 * jeu
    piece -= [boite(x, y - l1 / 2, fond + c, r + 1, l1, 100) for y in rangees(p) for x in (x0 - r, x1 - 1)]
    piece -= [boite(x - l2 / 2, y, fond, l2, r + 1, 100) for x in colonnes(p) for y in (y0 - r, y1 - 1)]
    # butées arrière, puis bosses des deux crans
    recul = p.interieur[2] - p.jeu_fond - arriere
    largeur = 10
    piece += [boite(x, arriere - 0.5, bas, largeur, recul + 0.5, haut - bas) for x in (g + 6, d - 6 - largeur)]
    k = p.chanfrein_tiroir
    for y, xs in ((arriere, (g - 1, d + 1)), (arriere + recul, (g - 1, d + 1))):
        arete = extrude(Plane.YZ.offset(xs[0]) * Polygon((y + 0.01, haut - k), (y + 0.01, haut + 1), (y - k - 1, haut + 1),
                                                       (y - k, haut), align=None), amount=xs[1] - xs[0])
        piece -= arete
    return piece + [bosse(p, x, p.cran_y + p.cran_ecart + course, s, haut - p.bosse[2], haut)
                    for course in (0, p.ouverture) for x, s in ((g, -1), (d, 1))]


def tiroir_a_plat(p):
    return Pos(0, 0, -p.z_tiroir[0]) * tiroir(p)


def hauteur_cloison(p):
    return p.tiroir_utile - 1


def cloison_longue_posee(p, y):
    """Cloison d'un côté à l'autre du tiroir, rainurée sur ses deux faces pour les cloisons courtes."""
    x0, x1, _, _ = p.tiroir_interieur
    z, e, h, j = p.z_tiroir[1], p.cloison_longue, hauteur_cloison(p), p.jeu_cloison
    r, c = p.rainure_cloison, p.tiroir_conge + 0.3
    s = r - j  # languette dans la rainure
    profil = [(x0 + c, z), (x1 - c, z), (x1 + s, z + c + s), (x1 + s, z + h), (x0 - s, z + h), (x0 - s, z + c + s)]
    piece = prisme_y(profil, y - e / 2, y + e / 2)
    w = p.cloison_courte + 2 * j
    return piece - [boite(x - w / 2, y + face, z - 1, w, r + 1, h + 2) for x in colonnes(p) for face in (-e / 2 - 1, e / 2 - r)]


def longueur_courte(p, pas):
    """Longueur d'une cloison courte pour `pas` pas de 10 : la même contre une paroi et entre deux longues."""
    return 10 * pas - p.cloison_longue + 2 * (p.rainure_cloison - p.jeu_cloison)


def cloison_courte_posee(p, x, ya, yb, pas):
    """Cloison courte centrée entre ya et yb : axes de deux cloisons longues, ou paroi du tiroir et axe."""
    _, _, y0, y1 = p.tiroir_interieur
    demi, longueur = p.cloison_longue / 2, longueur_courte(p, pas)
    a, b = ya if ya == y0 else ya + demi, yb if yb == y1 else yb - demi
    return boite(x - p.cloison_courte / 2, (a + b - longueur) / 2, p.z_tiroir[1], p.cloison_courte, longueur, hauteur_cloison(p))


def cloison_longue_a_plat(p):
    piece = Rot(90, 0, 0) * cloison_longue_posee(p, 0)
    return Pos(0, 0, -piece.bounding_box().min.Z) * piece


def cloison_courte_a_plat(p, pas):
    return boite(0, 0, 0, longueur_courte(p, pas), hauteur_cloison(p), p.cloison_courte)
