"""Support du Light Sensor : il se pose à plat ou incliné, tient le module et son câble, et ne fait pas d'ombre."""

import math

import pytest

pytest.importorskip("build123d")

from build123d import Axis, Pos, export_stl  # noqa: E402

from commun import ec30  # noqa: E402
from commun.formes import boite  # noqa: E402
from commun.lecture_stl import VIDE, triangles  # noqa: E402
from support_lumiere import support as s  # noqa: E402
from support_lumiere.livrables import PIECES  # noqa: E402
from support_lumiere.parametres import PARAMS as P  # noqa: E402


def commun(a, b):
    return (a & b).volume if a & b else 0


@pytest.fixture(scope="module")
def support():
    return s.support(P)


@pytest.fixture(scope="module")
def module():
    return s.module_pose(P, cables=True)


def test_une_seule_piece(support):
    assert support.is_valid
    assert len(support.solids()) == 1


def test_module_au_centre(module):
    c = s.module_pose(P).bounding_box()
    assert (c.center().X, c.center().Y) == pytest.approx((0, 0), abs=1e-6)
    assert (c.size.X, c.size.Y) == pytest.approx((28, 25), abs=1e-6)


def test_module_sur_ses_picots(support, module):
    assert commun(support, module) < VIDE
    for trou in P.trous_module:
        picot = ec30.picot(P, *trou)
        assert commun(picot, module) < VIDE
        assert commun(picot, Pos(0, 0, -0.1) * module) > 0.5  # la collerette porte le module
        # la tige, un peu plus grosse que son trou, y serre ; elle ne dépasse pas dessous
        assert 0 < commun(picot, support) < 6
        assert picot.bounding_box().min.Z > -P.table_epaisseur


def test_feuille_portee_au_dessus_du_module(module):
    picots = [ec30.picot(P, *t) for t in P.trous_feuille]
    assert all(commun(picot, module) < VIDE for picot in picots)
    haut = picots[0].bounding_box().max.Z
    assert haut > s.module_pose(P).bounding_box().max.Z + 1.2  # composants bas ; l'élément sensible en est un
    fiche = P.picot_collerette[1] + P.pcb_epaisseur / 2 + P.jacdac[2] / 2  # centrée sur le circuit
    assert haut == pytest.approx(fiche, abs=0.5)  # la fiche ne soulève presque pas la feuille


def test_rien_ne_fait_d_ombre(support):
    # tout le support reste sous le module
    assert support.bounding_box().max.Z == pytest.approx(0, abs=1e-6)


def test_a_plat_il_porte_sur_quatre_pieds(support):
    pieds = support.faces().filter_by(Axis.Z).group_by(Axis.Z)[0]
    assert len(pieds) == 4
    assert {round(f.center().Z, 6) for f in pieds} == {-P.hauteur}


def test_incline_il_porte_sur_sa_paroi(support):
    pose = s.incline(P) * support
    boite_pose = pose.bounding_box()
    assert boite_pose.min.Z == pytest.approx(0, abs=1e-6)
    dessous = [f for f in pose.faces() if abs(f.center().Z) < 1e-6]
    assert sum(f.area for f in dessous) > 1500
    # la face du module regarde vers -Y, relevée de 15° : le module reste sur ses picots
    face = max(support.faces().filter_by(Axis.Z).group_by(Axis.Z)[-1], key=lambda f: f.area)
    n = (s.incline(P) * face).normal_at()
    assert n.Y == pytest.approx(-math.cos(math.radians(15)), abs=1e-6)
    assert n.Z == pytest.approx(math.sin(math.radians(15)), abs=1e-6)


@pytest.mark.parametrize("position", ["a_plat", "incline"])
def test_stable(support, position):
    pose = s.incline(P) if position == "incline" else Pos(0, 0, P.hauteur)
    piece = pose * support
    g = piece.center()
    appui = (piece & boite(-100, -100, 0, 200, 200, 0.2)).bounding_box()
    marge = min(g.Y - appui.min.Y, appui.max.Y - g.Y)
    # angle dont il faut le pencher pour qu'il bascule, vers l'avant ou l'arrière
    assert math.degrees(math.atan2(marge, g.Z)) > 25


def test_bande_scratch_passe_autour_du_bord(support):
    (large, haut), (a, b) = P.bande, P.fente
    for cote in (1, -1):
        for x0, x1 in ((a, b), (P.pont[0] / 2, P.pont[0] / 2 + haut)):  # dans la fente, puis devant le bord
            x = x0 if cote > 0 else -x1
            assert commun(support, boite(x, -large / 2, -P.table_epaisseur - haut, x1 - x0, large, 20)) < VIDE
        x = a if cote > 0 else -P.pont[0] / 2
        dessous = boite(x, -large / 2, -P.table_epaisseur - haut, P.pont[0] / 2 - a, large, haut)
        assert commun(support, dessous) < VIDE
    # le manchon du câble finit avant la fente
    assert P.module_bord[0] + P.module_bord[1] + 10 - P.jacdac_recouvrement + P.jacdac_manchon < a


def test_impression_sans_support(tmp_path):
    import numpy as np

    piece = PIECES["support"](P)
    assert piece.bounding_box().min.Z == pytest.approx(0, abs=1e-6)
    export_stl(piece, str(tmp_path / "p.stl"))
    t = triangles(tmp_path / "p.stl")
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    aire = np.linalg.norm(n, axis=1) / 2
    ok = aire > 1e-9
    surplomb = (n[ok, 2] / (2 * aire[ok]) < -0.72) & (t[ok][:, :, 2].min(axis=1) > 0.01)
    assert aire[ok][surplomb].sum() == pytest.approx(0, abs=0.5)
