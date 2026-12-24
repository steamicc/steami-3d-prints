"""Support de l'écran : forme reprise d'Onshape, fixation sur le circuit, place de l'écran et de la nappe."""

import pytest

pytest.importorskip("build123d")

from commun.formes import boite, cylindre  # noqa: E402
from commun.lecture_stl import VIDE  # noqa: E402
from support_ecran.parametres import PARAMS as P  # noqa: E402
from support_ecran.support import support  # noqa: E402

# trous Ø 3 du circuit, relevés dans V1c-IndC/STEP de steami-reference-design (repère du Gerber)
TROUS_CIRCUIT = [(-14.0, 9.45), (14.01, 9.45), (-8.7, -23.3), (8.7, -23.3)]


@pytest.fixture(scope="module")
def piece():
    return support(P)


def commun(a, b):
    return (a & b).volume if a & b else 0


def test_forme_de_la_piece_onshape(piece):
    # valeurs de l'export STEP « Screen_Holder_V1c - Holder » du 2026-12-24
    assert piece.is_valid
    assert len(piece.solids()) == 1
    assert len(piece.faces()) == 46
    assert piece.volume == pytest.approx(2208.605, abs=0.05)
    b = piece.bounding_box()
    assert (b.min.X, b.min.Y, b.min.Z) == pytest.approx((-19.5, -25.545, 0), abs=1e-3)
    assert (b.max.X, b.max.Y, b.max.Z) == pytest.approx((19.5, 19.5, 5.7), abs=1e-3)


@pytest.mark.parametrize(("x", "y"), TROUS_CIRCUIT)
def test_trous_en_face_de_ceux_du_circuit(piece, x, y):
    assert commun(piece, cylindre(x, y, 0, 1.4, 2.5)) < VIDE
    # et de la matière tout autour pour tenir la vis
    anneau = cylindre(x, y, 0, 2.2, 2.5) - cylindre(x, y, 0, 1.5, 2.5)
    assert commun(piece, anneau) == pytest.approx(anneau.volume, rel=0.01)


def test_trous_de_la_languette_borgnes(piece):
    x, y = P.trous_languette
    assert commun(piece, cylindre(x, y, 3.8, 0.8, 1.5)) > 2.9


def test_ecran_pose_sur_le_fond(piece):
    # un disque de Ø 35,9 entre par le dessus et repose sur le fond
    assert commun(piece, cylindre(0, 0, 3.76, 17.95, 5)) < VIDE
    assert commun(piece, cylindre(0, 0, 3.65, 17.95, 0.1)) > 5


def test_passage_de_la_nappe(piece):
    # de l'écran vers le creux, sur toute la largeur du passage
    assert commun(piece, boite(-6.4, -20, 3.5, 11.8, 5, 2)) < VIDE


def test_ne_depasse_pas_la_hauteur_prevue_sur_la_carte():
    # la potence et la pile de plateaux comptent sur cette hauteur
    assert P.epaisseur <= P.carte_dessus
