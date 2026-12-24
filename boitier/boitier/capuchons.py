"""Capuchons des boutons : la croix, Menu, A et B. Ils entrent dans la façade par l'arrière ; leur collerette les retient."""

from build123d import Axis, Circle, Polygon, Pos, Rectangle, RectangleRounded, Rot, SlotOverall, chamfer, loft

from commun.formes import boite, cylindre, plaque


def croix_face(p, jeu=0):
    """La croix vue de face, agrandie de `jeu` de chaque côté, angles vifs."""
    longueur, largeur = (d + 2 * jeu for d in p.croix)
    return Rectangle(longueur, largeur) + Rectangle(largeur, longueur)


def menu_face(p, jeu=0):
    return Circle(p.menu_diametre / 2 + jeu)


def ab_face(p, jeu=0):
    """A et B : le grand côté selon X ; `poses` les tourne."""
    longueur, largeur = (d + 2 * jeu for d in p.ab)
    return SlotOverall(longueur, largeur)


def emplacements(p):
    """Contour (fonction de p et du jeu), centre, angle et jeu dans la façade de chaque capuchon."""
    return {
        "croix": (croix_face, p.croix_gerber, 0, p.croix_jeu),
        "menu": (menu_face, p.menu_gerber, 0, p.bouton_jeu),
        "a": (ab_face, p.bouton_a_gerber, p.ab_angle, p.bouton_jeu),
        "b": (ab_face, p.bouton_b_gerber, p.ab_angle, p.bouton_jeu),
    }


def croix(p, jeu=None):
    """Centrée sur le manche ; dessous plat, au bas de la collerette carrée, dont les coins la retiennent."""
    collier, bas, haut = p.croix_collerette
    sommet = p.capuchon_dessus
    corps = plaque(croix_face(p), bas, sommet - bas)
    corps = chamfer(corps.edges().group_by(Axis.Z)[-1], p.arete)
    collerette = plaque(RectangleRounded(collier, collier, 1), bas, haut - bas)
    cote, _, manche_haut = p.croix_manche
    cote += 2 * (p.croix_jeu_manche if jeu is None else jeu)
    e = p.croix_entree
    piece = corps + collerette - boite(-cote / 2, -cote / 2, bas, cote, cote, manche_haut - bas)
    piece -= loft([Pos(0, 0, bas) * Rectangle(cote + 2 * e, cote + 2 * e), Pos(0, 0, bas + e) * Rectangle(cote, cote)])
    pointe, taille, profondeur = p.fleche
    fleche = Polygon((pointe, 0), (pointe - taille, taille / 2), (pointe - taille, -taille / 2), align=None)
    for i in range(4):
        piece -= Rot(0, 0, 90 * i) * plaque(fleche, sommet - profondeur, 1)
    return piece


def croix_large(p):
    """Croix de rechange, au trou plus large."""
    return croix(p, p.croix_jeu_manche_large)


def capuchon(p, contour, largeur=None):
    """Capuchon d'un bouton rond, centré sur le poussoir. `largeur` limite la collerette aux deux bouts."""
    bas, sommet = p.bouton_sommet + p.bouton_garde, p.capuchon_dessus
    pied = p.collerette_bas
    corps = plaque(contour(p), pied, sommet - pied)
    corps = chamfer(corps.edges().group_by(Axis.Z)[-1], p.arete)
    # cône à 45° : il passe à l'aplomb du bord du trou à `collerette_jeu` sous la façade
    large = p.bouton_jeu + p.collerette_debord
    z_large = p.facade_dessous - p.collerette_jeu - p.collerette_debord
    collerette = plaque(contour(p, large), pied, z_large - pied)
    collerette += loft([Pos(0, 0, z_large) * contour(p, large), Pos(0, 0, z_large + large) * contour(p)])
    if largeur:
        collerette &= boite(-20, -largeur / 2, 0, 40, largeur, 20)
    return corps + collerette + cylindre(0, 0, bas, p.talon / 2, pied - bas)


def capuchon_menu(p):
    return capuchon(p, menu_face)


def capuchon_ab(p):
    return capuchon(p, ab_face, p.ab[1])


def poses(p):
    """Les quatre capuchons à leur place sur la carte."""
    formes = {"croix": croix(p), "menu": capuchon_menu(p), "a": capuchon_ab(p), "b": capuchon_ab(p)}
    return {nom: Pos(*centre, 0) * Rot(0, 0, angle) * formes[nom]
            for nom, (_, centre, angle, _) in emplacements(p).items()}


def croix_a_plat(p):
    return Pos(0, 0, -p.croix_collerette[1]) * croix(p)


def croix_large_a_plat(p):
    return Pos(0, 0, -p.croix_collerette[1]) * croix_large(p)


def capuchon_menu_a_plat(p):
    return Pos(0, 0, p.capuchon_dessus) * Rot(180, 0, 0) * capuchon_menu(p)


def capuchon_ab_a_plat(p):
    return Pos(0, 0, p.capuchon_dessus) * Rot(180, 0, 0) * capuchon_ab(p)
