"""Éprouvette du boîtier : capuchons libres mais captifs, façade à sa place sur la carte, impression sans support."""

import math

import numpy as np
import pytest

pytest.importorskip("build123d")

from build123d import Axis, Pos, export_stl  # noqa: E402

from boitier import capuchons, facade  # noqa: E402
from boitier.livrables import PIECES  # noqa: E402
from boitier.parametres import PARAMS as P  # noqa: E402
from commun.carte import carte_face  # noqa: E402
from commun.formes import boite, cylindre, plaque  # noqa: E402
from commun.lecture_stl import VIDE, triangles  # noqa: E402

# composants du dessus de la V1c sous la façade, relevés dans V1c-IndC/STEP : x min, x max, y min, y max, z max
COMPOSANTS = {
    "croix": (-17.81, -9.19, -44.81, -36.19, 2.14),
    "Menu": (-2.25, 2.25, -43.75, -37.25, 3.65),
    "B": (6.89, 14.11, -44.11, -36.89, 3.65),
    "A": (10.89, 18.11, -40.11, -32.89, 3.65),
    "LED RGB": (-2.7, 2.7, -34.5, -29.5, 1.5),
    "D16 à D18": (-19.54, -17.94, -34.9, -31.55, 0.7),
    "LED DAP et COM": (11.63, 13.63, -30.23, -28.61, 0.6),
    "autres": (-19.68, 18.1, -48.07, -34, 0.55),
}
# le bouton cède d'environ 0,25 mm ; 0,3 laisse une marge
COURSE = 0.3
BASCULE = math.degrees(math.atan2(0.25, 4.3 - P.croix_pivot))  # du manche : 0,25 mm à 4,3 mm du circuit


def commun(a, b):
    return (a & b).volume if a & b else 0


@pytest.fixture(scope="module")
def piece():
    return facade.eprouvette_facade(P)


@pytest.fixture(scope="module")
def poses():
    return capuchons.poses(P)


@pytest.fixture(scope="module")
def composants():
    return [boite(x0, y0, 0, x1 - x0, y1 - y0, z) for x0, x1, y0, y1, z in COMPOSANTS.values()]


def test_facade_sur_la_carte(piece, composants):
    circuit = plaque(carte_face(P), -P.pcb_epaisseur, P.pcb_epaisseur)
    for x, y in P.trous_bas_gerber:
        circuit -= cylindre(x, y, -P.pcb_epaisseur, P.trou_bas_diametre / 2, P.pcb_epaisseur)
    assert commun(piece, circuit) < VIDE
    for c in composants:
        assert commun(piece, c) < VIDE
    # la carte posée contre la façade touche les quatre appuis
    assert commun(piece, Pos(0, 0, 0.1) * circuit) > 4 * math.pi * 2**2 * 0.1 * 0.7


def test_facade_a_distance_du_support_de_l_ecran(piece):
    assert piece.bounding_box().max.Y < -25.545 - 0.5


@pytest.mark.parametrize("nom", ["croix", "menu", "a", "b"])
def test_capuchon_libre_et_captif(piece, poses, composants, nom):
    c = poses[nom]
    for dz in (0, -COURSE, 0.2):
        assert commun(piece, Pos(0, 0, dz) * c) < VIDE
    for obstacle in composants:
        assert commun(Pos(0, 0, -COURSE) * c, obstacle) < VIDE
    # la façade l'arrête avant qu'il sorte
    for dz in (1.6, 2.5, 3.5):
        assert commun(piece, Pos(0, 0, dz) * c) > 0.3


def test_capuchons_ne_se_touchent_pas(poses):
    formes = list(poses.values())
    for i, a in enumerate(formes):
        for b in formes[i + 1:]:
            assert commun(a, b) < VIDE
            assert a.distance_to(b) > 0.5


@pytest.mark.parametrize("fabriquer", [capuchons.croix, capuchons.croix_large])
@pytest.mark.parametrize("axe", [Axis.X, Axis.Y])
@pytest.mark.parametrize("sens", [1, -1])
def test_croix_inclinee(piece, poses, composants, fabriquer, axe, sens):
    # la croix bascule d'abord sur le manche, du jeu de l'emboîtement, puis avec le manche : la façade ne doit pas
    # l'arrêter avant, sinon la direction ne part pas
    forme = fabriquer(P)
    _, bas, haut = P.croix_manche
    jeu = P.croix_jeu_manche if fabriquer is capuchons.croix else P.croix_jeu_manche_large
    prise = haut - P.croix_collerette[1] - P.croix_entree
    angle = math.degrees(math.atan2(2 * jeu, prise))
    milieu = Pos(0, 0, (bas + haut) / 2)
    forme = milieu * (milieu.inverse() * forme).rotate(axe, sens * angle)
    pivot = Pos(0, 0, P.croix_pivot)
    croix = Pos(*P.croix_gerber, 0) * pivot * (pivot.inverse() * forme).rotate(axe, sens * BASCULE)
    assert commun(piece, croix) < VIDE
    assert commun(croix, poses["menu"]) < VIDE
    for c in composants:
        assert commun(croix, c) < VIDE


def test_croix_captive_decalee(piece, poses):
    # décalée de tout le jeu du trou, elle reste retenue
    for dx, dy in ((1, 0), (1, 1), (-1, 1)):
        assert commun(piece, Pos(dx * P.croix_jeu, dy * P.croix_jeu, 2) * poses["croix"]) > 0.3


def test_levre_des_gorges(piece):
    # au-dessus de la gorge du haut, assez de matière pour retenir l'élastique
    assert P.eprouvette_haut - (P.gorges[0] + P.gorge[0] / 2) >= 1.5


def test_croix_emboitee_sur_son_manche(poses):
    cote, bas, haut = P.croix_manche
    x, y = P.croix_gerber
    manche = boite(x - cote / 2, y - cote / 2, bas, cote, cote, haut - bas)
    assert commun(poses["croix"], manche) < VIDE
    # posée dessus : 0,05 plus bas, elle le touche ; relevée jusqu'à la façade, elle le tient encore
    assert commun(Pos(0, 0, -0.05) * poses["croix"], manche) > 0.1
    leve = P.facade_dessous - P.croix_collerette[2]
    assert haut - (P.croix_collerette[1] + leve) >= 0.3


@pytest.mark.parametrize(("nom", "centre"), [("menu", P.menu_gerber), ("a", P.bouton_a_gerber), ("b", P.bouton_b_gerber)])
def test_capuchon_au_dessus_de_son_bouton(poses, nom, centre):
    poussoir = cylindre(*centre, 0, 1.2, P.bouton_sommet)
    assert commun(poses[nom], poussoir) < VIDE
    assert commun(Pos(0, 0, -0.25) * poses[nom], poussoir) > 0.1


def test_capuchons_depassent_de_la_facade(poses):
    for c in poses.values():
        assert c.bounding_box().max.Z - P.facade_dessus == pytest.approx(1.2)


def test_matiere_entre_a_et_b(piece):
    (xa, ya), (xb, yb) = P.bouton_a_gerber, P.bouton_b_gerber
    milieu = Pos((xa + xb) / 2, (ya + yb) / 2, 0)
    cloison = milieu * boite(-0.45, -2, P.facade_dessous + 0.1, 0.9, 4, 1).rotate(Axis.Z, 45)
    assert commun(piece, cloison) == pytest.approx(cloison.volume, rel=1e-3)
    # au ras de la façade, les trous sont évasés : il doit rester de quoi poser un cordon de plastique
    bord = milieu * boite(-0.3, -1.5, P.facade_dessus - 0.1, 0.6, 3, 0.1).rotate(Axis.Z, 45)
    assert commun(piece, bord) == pytest.approx(bord.volume, rel=1e-3)


@pytest.mark.parametrize("nom", list(PIECES))
def test_impression_sans_support(tmp_path, nom):
    forme = PIECES[nom](P)
    assert forme.is_valid
    assert len(forme.solids()) == 1
    assert forme.bounding_box().min.Z == pytest.approx(0, abs=1e-6)
    export_stl(forme, str(tmp_path / "p.stl"))
    t = triangles(tmp_path / "p.stl")
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    aire = np.linalg.norm(n, axis=1)
    pente = n[:, 2] / np.where(aire > 0, aire, 1)
    surplomb = (pente < -0.75) & (t[:, :, 2].min(axis=1) > 0.01)
    # 45° donne -0,707 ; le maillage des cônes ajoute un peu. Seul plafond admis : celui du trou du manche de la croix (pont de 2 mm)
    assert aire[surplomb].sum() / 2 < (6 if nom.startswith("croix") else 0.01)
