"""Éprouvette du Magnet Sensor : les plaques entrent dans les fentes et donnent la distance annoncée."""

import pytest

pytest.importorskip("build123d")

from build123d import Pos, export_stl  # noqa: E402

from commun import ec30  # noqa: E402
from commun.lecture_stl import VIDE, triangles  # noqa: E402
from support_aimant import eprouvette as s  # noqa: E402
from support_aimant.livrables import PIECES  # noqa: E402
from support_aimant.parametres import PARAMS as P  # noqa: E402


def commun(a, b):
    return (a & b).volume if a & b else 0


@pytest.fixture(scope="module")
def base():
    return s.base(P)


@pytest.mark.parametrize("nom", list(PIECES))
def test_une_seule_piece(nom):
    piece = PIECES[nom](P)
    assert piece.is_valid
    assert len(piece.solids()) == 1


@pytest.mark.parametrize("fente", ["A", "B"])
def test_porte_module_dans_ses_fentes(base, fente):
    plaque = s.porte_module_pose(P, fente)
    assert commun(base, plaque) < VIDE
    for d in (0.2, -0.2):
        assert commun(base, Pos(0, d, 0) * plaque) > 10  # calé dans les deux sens
        assert commun(base, Pos(d, 0, 0) * plaque) > 1
    assert commun(base, s.module_pose(P, fente, cables=True)) < VIDE


@pytest.mark.parametrize("distance", P.distances)
def test_distance_de_l_aimant(base, distance):
    plaque = s.porte_aimant_pose(P, distance)
    assert commun(base, plaque) < VIDE
    for d in (0.2, -0.2):
        assert commun(base, Pos(0, d, 0) * plaque) > 10
    # l'aimant s'appuie sur la face arrière ; la distance part du circuit du module
    for fente, ajout in (("A", 0), ("B", P.recul_b)):
        module = s.module_pose(P, fente)
        assert plaque.bounding_box().max.Y - module.bounding_box().max.Y == pytest.approx(distance + ajout, abs=1e-6)


def test_porte_aimant_ne_touche_pas_le_module():
    face = s.porte_aimant_pose(P, min(P.distances)).bounding_box().min.Y
    # fiche Jacdac centrée sur le circuit : c'est elle qui dépasse le plus
    assert face > P.circuit - P.pcb_epaisseur / 2 + P.jacdac[2] / 2 + 0.5


def test_pas_de_2_5():
    a = {d + ajout for d in P.distances for ajout in (0, P.recul_b)}
    assert {10 + 2.5 * k for k in range(21)} <= a


def test_module_centre_sur_la_croix():
    c = s.module_pose(P).bounding_box().center()
    assert (c.X, c.Z) == pytest.approx((0, P.axe), abs=1e-6)
    gravure = s.boite(-P.plaque[0] / 2, 0, P.porte_aimant - 0.1, P.plaque[0], P.plaque[1], 0.1) - s.porte_aimant(P)
    croix = max(gravure.solids(), key=lambda v: v.bounding_box().size.Y)  # le reste est le chanfrein du bas
    centre = croix.bounding_box().center()
    assert (centre.X, centre.Y) == pytest.approx((0, P.axe), abs=1e-6)


def test_croix_du_cote_de_l_aimant():
    arriere = s.porte_aimant_pose(P, 20)
    y = P.circuit + 20
    assert commun(arriere, s.boite(-1, y - 0.3, P.axe - 0.2, 2, 0.3, 0.4)) < VIDE


def test_module_sur_ses_picots():
    plaque, module = s.porte_module_pose(P), s.module_pose(P, cables=True)
    for trou in P.trous_module:
        picot = s.sur_porte_module(P, ec30.picot(P, *trou))
        assert commun(picot, module) < VIDE
        assert 0 < commun(picot, plaque) < 6
        assert picot.bounding_box().min.Y > -P.porte_module


@pytest.mark.parametrize("nom", list(PIECES))
def test_impression_sans_support(nom, tmp_path):
    import numpy as np

    piece = PIECES[nom](P)
    assert piece.bounding_box().min.Z == pytest.approx(0, abs=1e-6)
    export_stl(piece, str(tmp_path / "p.stl"))
    t = triangles(tmp_path / "p.stl")
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    aire = np.linalg.norm(n, axis=1) / 2
    ok = aire > 1e-9
    surplomb = (n[ok, 2] / (2 * aire[ok]) < -0.72) & (t[ok][:, :, 2].min(axis=1) > 0.01)
    assert aire[ok][surplomb].sum() == pytest.approx(0, abs=0.5)
