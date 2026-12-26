"""Socle de mesure : la carte se pose, se retire, garde ses branchements ; le panneau entre et cache l'écran."""

import math

import pytest

pytest.importorskip("build123d")

from build123d import Polygon, Pos, Rot, export_stl  # noqa: E402

from commun import carte as c  # noqa: E402
from commun.formes import boite, cylindre, plaque  # noqa: E402
from commun.lecture_stl import VIDE, triangles  # noqa: E402
from socle_mesure import socle as s  # noqa: E402
from socle_mesure.livrables import PIECES  # noqa: E402
from socle_mesure.parametres import PARAMS as P  # noqa: E402

COTES = pytest.mark.parametrize("cote", [1, -1], ids=["droite", "gauche"])


def gerber(objet):
    """Les volumes de contrôle de `commun` sont centrés sur la carte : retour au repère du Gerber."""
    return Pos(*P.carte_centre, 0) * objet


def commun(a, b):
    return (a & b).volume if a & b else 0


@pytest.fixture(scope="module")
def socle():
    return s.socle(P)


@pytest.fixture(scope="module")
def carte():
    return gerber(c.carte_enveloppe(P))


def test_une_seule_piece(socle):
    assert socle.is_valid
    assert len(socle.solids()) == 1
    assert len(s.panneau(P).solids()) == 1


def test_branchements_libres(socle, carte):
    for volume in (carte, *(gerber(f(P)) for f in (c.connecteurs_j3_j4, c.jacdac_connecteurs, c.fiche_usb))):
        assert commun(socle, volume) < VIDE


def test_carte_portee_aux_quatre_coins(socle, carte):
    pose = Pos(0, 0, -0.1) * carte
    for x in (-40, 0):
        for y in (-70, 0):
            assert commun(socle & boite(x, y, -30, 40, 70, 40), pose) > 0.5, (x, y)


def test_carte_calee(socle, carte):
    for dx, dy in ((0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6)):
        assert commun(socle, Pos(dx, dy, 0) * carte) > 0.05, (dx, dy)
    assert commun(socle, Pos(0, 0, 2.5) * carte) > 0.05  # les becs la retiennent


@pytest.mark.parametrize("angle", [2, 6, 12])
def test_carte_se_retire_en_soulevant_le_bout_usb(socle, angle):
    # pivot sur l'arête du bas du bout micro:bit ; un léger recul vers l'USB est permis (contour allégé : calcul plus court)
    y, z = P.carte_bbox[0][1], -P.pcb_epaisseur
    circuit = plaque(Polygon(*P.carte_contour[::4], align=None), z, P.pcb_epaisseur)
    tournee = Pos(0, y, z) * Rot(angle, 0, 0) * Pos(0, -y, -z) * circuit
    assert any(commun(socle, Pos(0, dy, dz) * tournee) < VIDE for dy in (0, 0.2, 0.5, 1) for dz in (0.05, 0.3, 0.6))


def test_boutons_entre_les_appuis():
    for x, y in (P.bouton_a_gerber, P.bouton_b_gerber, P.croix_gerber, P.menu_gerber):
        assert P.appui_avant[2] < y < P.appui_arriere[0]
        assert abs(x) < P.appui_avant[1] - 10


def test_reset_accessible_par_dessous(socle):
    # SW1 (pick and place de la V1c) : place pour un doigt, de la table jusqu'à la carte
    assert commun(socle, cylindre(-10, -10.5, P.z_table, 12, P.hauteur_carte)) < VIDE


def test_peu_de_matiere_sous_la_carte(socle):
    sous = plaque(c.carte_face(P), P.z_table, P.hauteur_carte)
    assert commun(socle, sous) < 0.06 * sous.volume


@COTES
def test_panneau_entre_sans_toucher_la_carte(socle, carte, cote):
    panneau = s.panneau_pose(P, cote)
    assert commun(socle, panneau) < VIDE
    for volume in (carte, gerber(c.jacdac_connecteurs(P))):
        assert commun(panneau, volume) < VIDE
    # retenu dans les deux sens, à 0,3 près
    for d in (0.4, -0.4):
        assert commun(socle, Pos(d, 0, 0) * panneau) > 1


LED = [(0, -32), (12.03, -29.42), (13.23, -29.42), (-3.56, 22.73), (-5.88, 22.06), (-8.13, 21.21)]  # pick and place


def cache(cote, x, y, z, azimut, site):
    """La droite qui part de (x, y, z), avec cet azimut et cette hauteur, est-elle arrêtée par le panneau ?"""
    d = P.panneau_x - cote * x
    yp = y + d * math.tan(math.radians(azimut))
    zp = z + d / math.cos(math.radians(azimut)) * math.tan(math.radians(site))
    encoche = abs(yp) < P.encoche[0] / 2 and zp < P.encoche[1]
    return P.panneau_y[0] < yp < P.panneau_y[1] and P.panneau_z[0] < zp < P.panneau_z[1] and not encoche


@COTES
def test_panneau_cache_l_ecran(cote):
    # d'en face jusqu'à 50° plus haut ; à 40° de biais jusqu'à 42°
    for k in range(24):
        x, y = 18 * math.cos(k * math.tau / 24), 18 * math.sin(k * math.tau / 24)
        for azimut, site in ((0, 0), (0, 50), (-40, 0), (40, 0), (-40, 42), (40, 42)):
            assert cache(cote, x, y, P.carte_dessus, azimut, site), (x, y, azimut, site)


@COTES
def test_panneau_cache_les_led(cote):
    for x, y in LED:
        for azimut in (-38, -20, 0, 20, 38):
            for site in (3, 20, 40):
                assert cache(cote, x, y, 0.5, azimut, site), (x, y, azimut, site)


def test_cable_tenu_a_hauteur_de_la_prise():
    assert -P.pcb_epaisseur - 4 < P.attache_dessus < -P.pcb_epaisseur


@pytest.mark.parametrize("nom", list(PIECES))
def test_impression_sans_support(nom, tmp_path):
    """Sous 45°, seul le pont du tunnel de l'attache, court, reste à franchir."""
    import numpy as np

    piece = PIECES[nom](P)
    assert piece.bounding_box().min.Z == pytest.approx(0, abs=1e-6)
    export_stl(piece, str(tmp_path / "p.stl"))
    t = triangles(tmp_path / "p.stl")
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    aire = np.linalg.norm(n, axis=1) / 2
    ok = aire > 1e-9
    pente = n[ok, 2] / (2 * aire[ok])
    surplomb = (pente < -0.72) & (t[ok][:, :, 2].min(axis=1) > 0.01)
    pont = P.attache[1] * P.attache_tunnel[0] if nom == "socle" else 0
    assert aire[ok][surplomb].sum() == pytest.approx(pont, abs=0.5)
