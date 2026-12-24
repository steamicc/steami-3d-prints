"""Établi Jacdac : blocs, joint, pile, tiroir, cloisons et place de la carte. Chaque essai vaut pour l'éprouvette et le bloc réel."""

from dataclasses import replace
from functools import lru_cache

import numpy as np
import pytest

pytest.importorskip("build123d")

from build123d import Pos, Rot, export_stl  # noqa: E402

from commun import ec30  # noqa: E402
from commun.formes import boite, cylindre  # noqa: E402
from commun.lecture_stl import VIDE, triangles  # noqa: E402
from etabli_jacdac import bloc as b  # noqa: E402
from etabli_jacdac import tiroir as t  # noqa: E402
from etabli_jacdac.livrables import PIECES  # noqa: E402
from etabli_jacdac.parametres import EPROUVETTE, PARAMS  # noqa: E402
from rangement_cartes import plateau  # noqa: E402
from rangement_cartes.parametres import PARAMS as RANGEMENT  # noqa: E402

TAILLES = pytest.mark.parametrize("p", [EPROUVETTE, PARAMS], ids=["éprouvette", "bloc"])

bloc = lru_cache(b.bloc)
tiroir = lru_cache(t.tiroir)


def commun(a, c):
    return (a & c).volume if a & c else 0


def demi_tour(p, piece):
    """Bloc du fond d'un carré : tourné d'un demi-tour, derrière le premier."""
    return Pos(p.largeur, 2 * p.profondeur, 0) * Rot(0, 0, 180) * piece


def test_dimensions():
    boite_bloc = bloc(PARAMS).bounding_box()
    assert (boite_bloc.size.X, boite_bloc.size.Y) == pytest.approx((159.8, 169.8))
    assert boite_bloc.size.Z == pytest.approx(38 + 1.5)
    x0, x1, y0, y1 = PARAMS.tiroir_interieur
    assert (x1 - x0, y1 - y0) == pytest.approx((144.8, 157))


@TAILLES
def test_trous_libres_au_pas_de_10(p):
    r, h = p.picot_tige[0] / 2, p.picot_tige[1]
    centres = [ec30.trou(p, c, g) for c in range(p.grille[0]) for g in range(p.grille[1])]
    for x, y in [*centres, *p.pions_carte]:
        assert commun(bloc(p), cylindre(x, y, -h, r, h)) < VIDE, (x, y)
    # le pas continue à travers les joints : le premier trou du voisin est à 10 du dernier
    (x0, y0), (x1, y1) = centres[0], centres[-1]
    assert x0 + p.largeur - x1 == 10
    assert y0 + p.profondeur - y1 == 10


@TAILLES
def test_grille_symetrique(p):
    centres = {ec30.trou(p, c, g) for c in range(p.grille[0]) for g in range(p.grille[1])}
    assert {(p.largeur - x, p.profondeur - y) for x, y in centres} == centres


@TAILLES
def test_blocs_en_carre(p):
    piece = bloc(p)
    assert commun(piece, Pos(p.largeur, 0, 0) * piece) < VIDE
    assert commun(piece, demi_tour(p, piece)) < VIDE


@TAILLES
def test_cles_libres_et_captives(p):
    cles = b.cles_posees(p)
    assert len(cles) == len(p.queues_cote) + len(p.queues_arriere)
    voisins = [Pos(p.largeur, 0, 0) * bloc(p)] * len(p.queues_cote) + [demi_tour(p, bloc(p))] * len(p.queues_arriere)
    for cle, voisin in zip(cles, voisins):
        # serrée dans un bloc par deux petites arêtes, elle n'en tombe pas ; libre dans l'autre, qui se retire en le levant
        assert 0.05 < commun(cle, bloc(p)) < 1
        assert commun(cle, voisin) < VIDE
        assert cle.bounding_box().min.Z >= -p.hauteur  # ne dépasse pas dessous
    # écarter le voisin d'un millimètre bute sur les clés, dans les deux sens
    cote, arriere = cles[0], cles[-1]
    assert commun(cote, Pos(p.largeur + 1, 0, 0) * bloc(p)) > 1
    assert commun(arriere, Pos(0, 1, 0) * demi_tour(p, bloc(p))) > 1


@TAILLES
def test_pile(p):
    dessous, dessus = bloc(p), Pos(0, 0, p.hauteur) * bloc(p)
    assert commun(dessous, dessus) < VIDE
    for dx, dy in ((0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6)):
        assert commun(dessous, Pos(dx, dy, 0) * dessus) > VIDE  # calée
    # posée à demi-tour aussi, tiroir de l'autre côté
    assert commun(dessous, Pos(p.largeur, p.profondeur, 0) * Rot(0, 0, 180) * dessus) < VIDE


@TAILLES
def test_tiroir_libre(p):
    # fermé, à mi-course, ouvert au second cran : aucune bosse en face d'une autre
    for course in (0, p.ouverture - 5, p.ouverture):
        assert commun(bloc(p), Pos(0, -course, 0) * tiroir(p)) < VIDE, course
    assert tiroir(p).bounding_box().min.Y == pytest.approx(p.jeu_bloc)  # façade au ras du bloc


@TAILLES
def test_tiroir_retenu(p):
    piece, d = bloc(p), tiroir(p)
    assert commun(piece, Pos(0, 0, -0.3) * d) > 1  # posé sur la glissière
    assert commun(piece, Pos(0, 0, p.jeu_haut + 0.5) * d) > 0.1  # ne se soulève pas de plus que le jeu
    assert commun(piece, Pos(0, p.jeu_fond + 0.3, 0) * d) > 0.1  # butées
    for course in (p.cran_ecart, p.ouverture + p.cran_ecart):  # les deux crans
        assert commun(piece, Pos(0, -course, 0) * d) > 0.2, course


def test_cran_suit_les_parametres():
    for change in ({"bosse": (0.45, 6, 8)}, {"jeu_tiroir": 0.45}):
        p = replace(EPROUVETTE, **change)
        assert commun(bloc(p), tiroir(p)) < VIDE, change
    for bosse in (0.5, 0.2):  # frotterait partout ; ne retiendrait plus
        with pytest.raises(ValueError, match="bosse"):
            t.tiroir(replace(PARAMS, bosse=(bosse, 6, 8)))


def test_tiroir_incline_repousse_sans_accrocher():
    # ouvert, il penche de 0,9° environ ; son arête arrière ne doit pas buter de face sur une nervure
    p = PARAMS
    (_, _, haut), (_, _, _, y1) = p.z_tiroir, p.tiroir_interieur
    arriere = y1 + p.tiroir_paroi
    for y in (arriere, p.interieur[2] - p.jeu_fond):
        for x in (p.largeur / 2, p.interieur[0] + 12):
            coin = boite(x, y - 0.35, haut - 0.35, 1, 0.35, 0.35)
            assert commun(tiroir(p), coin) < VIDE


def test_matiere_sur_l_arete_du_tiroir():
    # sans le congé intérieur, le biseau de la glissière percerait presque le fond
    p = PARAMS
    x, _, _ = p.interieur
    (bas, _, _), y = p.z_tiroir, p.profondeur / 2 + 3
    biseau = -p.hauteur + sum(p.glissiere)  # x - xi + z = biseau
    for z in np.arange(bas + 0.2, bas + 3, 0.4):
        temoin = boite(x + biseau - z + 0.05, y, z, 1.8, 0.5, 0.05)
        assert commun(tiroir(p), temoin) > 0.98 * temoin.volume, z


@TAILLES
def test_cloisons(p):
    d = tiroir(p)
    x0, x1, y0, y1 = p.tiroir_interieur
    rangees = t.rangees(p)
    y = rangees[len(rangees) // 2]
    longue = t.cloison_longue_posee(p, y)
    assert commun(d, longue) < VIDE
    for dy in (0.5, -0.5):
        assert commun(d, Pos(0, dy, 0) * longue) > 0.1  # tenue par ses rainures
    x = t.colonnes(p)[1]
    # contre la façade, puis entre deux longues
    avant = t.cloison_courte_posee(p, x, y0, rangees[0], 1)
    assert commun(d, avant) + commun(t.cloison_longue_posee(p, rangees[0]), avant) < VIDE
    for dx in (0.5, -0.5):
        assert commun(d, Pos(dx, 0, 0) * avant) > 0.1
    derniere = rangees[-1]
    arriere = t.cloison_courte_posee(p, x, derniere, y1, 1)
    assert commun(d, arriere) + commun(t.cloison_longue_posee(p, derniere), arriere) < VIDE
    if len(rangees) > 3:
        milieu = t.cloison_courte_posee(p, x, rangees[0], rangees[3], 3)
        assert sum(commun(t.cloison_longue_posee(p, rangees[i]), milieu) for i in (0, 3)) < VIDE


@pytest.mark.parametrize("p", [EPROUVETTE, PARAMS], ids=["éprouvette", "bloc"])
def test_plateau_de_carte(p):
    # le plateau se pose à plat, contre le joint de gauche, sur ses deux pions
    (x1, y1), (x2, _) = RANGEMENT.pions
    (px, py), (qx, _) = p.pions_carte
    assert px - qx == x1 - x2
    place = Pos(px - x1, py - y1, RANGEMENT.support_epaisseur) * plateau.plateau_carte(RANGEMENT)
    assert place.bounding_box().min.X == pytest.approx(0)
    assert place.bounding_box().min.Z == pytest.approx(0)
    dehors = boite(-50, -50, 0.001, 300, 300, 50)
    pions = [Pos(x, y, -p.picot_tige[1]) * b.pion_carte_debout(p) & dehors for x, y in p.pions_carte]
    for pion in pions:
        assert commun(place, pion) < VIDE
    for dx, dy in ((0.3, 0), (-0.3, 0), (0, 0.3), (0, -0.3)):
        assert sum(commun(Pos(dx, dy, 0) * place, pion) for pion in pions) > VIDE


def test_module_a_cheval_sur_le_joint():
    p = EPROUVETTE
    module = ec30.module(p, (2, 2), 6, 1)  # trous en x = 65 et 85 : un de chaque côté du joint
    assert commun(bloc(p), module) < VIDE
    voisin = ec30.trou(p, 1, 1)
    picots = [ec30.picot(p, 6, 1), Pos(p.largeur + voisin[0], voisin[1], -p.picot_tige[1]) * ec30.picot_debout(p)]
    for picot in picots:
        assert commun(picot, module) < VIDE


def sans_support(forme, chemin, plafonds):
    assert forme.is_valid
    assert len(forme.solids()) == 1
    assert forme.bounding_box().min.Z == pytest.approx(0, abs=1e-6)
    export_stl(forme, str(chemin))
    tri = triangles(chemin)
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    aire = np.linalg.norm(n, axis=1)
    pente = n[:, 2] / np.where(aire > 0, aire, 1)
    surplomb = (pente < -0.75) & (tri[:, :, 2].min(axis=1) > 0.01)
    assert aire[surplomb].sum() / 2 < plafonds


# plafonds admis, en mm² : fonds des trous de tige au-dessus des parois (moitié de Ø 4,2), dessous des bosses (0,4 de
# saillie), rainures de la face de dessous des cloisons (ponts de 2 mm), arêtes de serrage de la clé (0,2 de saillie)
PLAFONDS = {"eprouvette-bloc": 115, "eprouvette-tiroir": 10, "eprouvette-cloison-longue": 115, "eprouvette-cle": 5}


@pytest.mark.parametrize("nom", list(PIECES))
def test_impression_sans_support(tmp_path, nom):
    sans_support(PIECES[nom](PARAMS), tmp_path / "p.stl", PLAFONDS.get(nom, 0.01))


def test_impression_du_bloc_reel(tmp_path):
    piece = b.bloc_a_plat(PARAMS)
    taille = piece.bounding_box().size
    assert max(taille.X, taille.Y) < 256
    sans_support(piece, tmp_path / "bloc.stl", 400)
    sans_support(t.tiroir_a_plat(PARAMS), tmp_path / "tiroir.stl", 10)
