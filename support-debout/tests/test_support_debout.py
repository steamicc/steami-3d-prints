"""Support debout : la carte entre par le haut, tient, garde ses branchements ; le capteur a le champ libre."""

import math

import pytest

pytest.importorskip("build123d")

from build123d import Align, Cone, Polygon, Pos, Rot, export_stl  # noqa: E402

from commun import carte as c  # noqa: E402
from commun.formes import boite, cylindre, plaque  # noqa: E402
from commun.lecture_stl import VIDE, triangles  # noqa: E402
from support_debout import support as s  # noqa: E402
from support_debout.livrables import PIECES  # noqa: E402
from support_debout.parametres import PARAMS as P  # noqa: E402

BOUTONS = {"A": P.bouton_a_gerber, "B": P.bouton_b_gerber, "menu": P.menu_gerber, "croix": P.croix_gerber}


# Composants les plus écartés dans la zone des rainures, y < -41 (pick and place de la V1c) : x, y, demi-longueur au plus
PROCHES = {"C36": (-19.1, -42.8, 0.9), "R41": (-19.1, -41.9, 0.9), "J9": (-19.41, -45.4, 2), "D11": (17.82, -49.8, 1.3),
           "D21": (-16.45, -47.31, 1.3)}
COMPOSANTS_X = 21.5


def debout(objet):
    """Volume de contrôle de `commun`, centré sur la carte, placé sur la carte debout."""
    return s.dresser(P, Pos(*P.carte_centre, 0) * objet)


def commun(a, b):
    return (a & b).volume if a & b else 0


@pytest.fixture(scope="module")
def support():
    return s.support(P)


@pytest.fixture(scope="module")
def carte():
    """L'enveloppe de `commun` suppose des composants jusqu'au bord : dans les rainures, ils s'arrêtent à COMPOSANTS_X."""
    volume = debout(c.carte_enveloppe(P))
    for x in (COMPOSANTS_X, -40):
        for y, e in ((-20, 20), (P.pcb_epaisseur, 20)):
            volume -= boite(x, y, -1, 40 - COMPOSANTS_X, e, P.rainure_hauteur + 1)
    return volume


def test_composants_a_l_ecart_des_rainures():
    for nom, (x, y, demi) in PROCHES.items():
        assert y - P.carte_bbox[0][1] < P.rainure_hauteur, nom
        assert abs(x) + demi < COMPOSANTS_X < P.rainure_x, nom


@pytest.fixture(scope="module")
def circuit():
    # contour allégé : calcul plus court
    return s.dresser(P, plaque(Polygon(*P.carte_contour[::4], align=None), -P.pcb_epaisseur, P.pcb_epaisseur))


def test_une_seule_piece(support):
    assert support.is_valid
    assert len(support.solids()) == 1


def test_carte_debout_bout_micro_bit_en_bas(carte):
    boite_carte = carte.bounding_box()
    assert boite_carte.min.Z == pytest.approx(0, abs=0.01)
    assert boite_carte.min.Y == pytest.approx(-P.carte_dessus)  # l'écran regarde vers -Y
    assert P.capteur[2] == pytest.approx(68.44, abs=0.01)


def test_branchements_libres(support, carte):
    for volume in (carte, *(debout(f(P)) for f in (c.connecteurs_j3_j4, c.jacdac_connecteurs, c.fiche_usb))):
        assert commun(support, volume) < VIDE


@pytest.mark.parametrize("hauteur", [0.5, 5, 12, 21, 40])
def test_carte_entre_par_le_haut(support, carte, hauteur):
    assert commun(support, Pos(0, 0, hauteur) * carte) < VIDE


def test_carte_tenue(support, circuit):
    for dx, dy, dz in ((0.6, 0, 0), (-0.6, 0, 0), (0, 0.4, 0), (0, -0.4, 0), (0, 0, -0.2)):
        assert commun(support, Pos(dx, dy, dz) * circuit) > 0.5, (dx, dy, dz)


@pytest.mark.parametrize("angle", [1.5, -1.5])
def test_carte_penche_peu(support, circuit, angle):
    # à 1,5°, le capteur avancerait de 1,8 mm : la rainure l'en empêche, où que soit le pivot
    for z in (0, 10, 20):
        for dy in (-0.15, 0, 0.15):
            pose = Pos(0, dy + 0.8, z) * Rot(angle, 0, 0) * Pos(0, -0.8, -z) * circuit
            assert commun(support, pose) > 0.01, (z, dy)


@pytest.mark.parametrize("nom", list(BOUTONS))
def test_boutons_pincables(support, nom):
    x, y = BOUTONS[nom]
    # devant : un doigt de 14 mm de large, jusqu'au poussoir
    assert commun(support, s.dresser(P, cylindre(x, y, P.bouton_corps, 7, 40))) < VIDE
    # derrière : la plaque offre une surface pleine de 8 mm de diamètre
    derriere = s.dresser(P, cylindre(x, y, -P.plaque_y - P.plaque[0], 4, P.plaque[0]))
    assert commun(support, derriere) == pytest.approx(derriere.volume, rel=1e-3)


def test_champ_du_capteur_libre(support):
    # cône de 27° (24 cm de diamètre à 50 cm), jusqu'au bout de la base et au-delà
    x, y, z = P.capteur
    cone = Cone(1, 1 + 200 * math.tan(math.radians(13.5)), 200, align=(Align.CENTER, Align.CENTER, Align.MIN))
    assert commun(support, Pos(x, y, z) * Rot(90, 0, 0) * cone) < VIDE


def test_traits_dans_le_plan_et_dans_l_axe_du_capteur(support):
    x, y, _ = P.capteur
    for gauche in (P.base[0] / 2 - 5, -P.base[0] / 2 + 2):
        assert commun(support, boite(gauche, y - 0.3, -0.5, 3, 0.6, 0.4)) < VIDE
    assert commun(support, boite(x - 0.3, -P.base[1] + 1, -0.5, 0.6, 10, 0.4)) < VIDE


def test_impression_sans_support(tmp_path):
    """Sous 45°, seul le pont du tunnel de l'attache, court, reste à franchir."""
    import numpy as np

    piece = PIECES["support"](P)
    assert piece.bounding_box().min.Z == pytest.approx(0, abs=1e-6)
    export_stl(piece, str(tmp_path / "p.stl"))
    t = triangles(tmp_path / "p.stl")
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    aire = np.linalg.norm(n, axis=1) / 2
    ok = aire > 1e-9
    surplomb = (n[ok, 2] / (2 * aire[ok]) < -0.72) & (t[ok][:, :, 2].min(axis=1) > 0.01)
    assert aire[ok][surplomb].sum() == pytest.approx(P.attache[0] * P.attache_tunnel[0], abs=0.5)
