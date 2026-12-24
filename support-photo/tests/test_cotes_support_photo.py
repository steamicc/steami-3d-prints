"""Cotes des plans, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from support_photo.livrables import PARAMS, PLANS  # noqa: E402


@pytest.fixture(scope="module")
def cotes():
    return {nom: fabriquer(PARAMS).cotes for nom, fabriquer in PLANS.items()}


@pytest.mark.parametrize(
    ("plan", "nom", "attendu"),
    [
        ("bras", "logement_largeur", 49.76 + 2 * 0.5),
        ("bras", "logement_longueur", 100.06 + 2 * 0.5),
        ("bras", "ouverture_anneau", 47.74 + 3),
        ("bras", "jonction_entraxe", 30),
        ("bras", "plot_hauteur", 17.08 - 7.48),
        ("bras", "plateau_epaisseur", 5),
        ("socle", "socle_epaisseur", 16),
        ("socle", "logement_profondeur", 13),
        ("socle", "empreinte_profondeur", 5),
        ("socle", "empreinte_largeur", 44 + 2 * 0.2),
        ("socle", "pions_entraxe", 55),
        ("socle", "boussole_creux", 20 + 2 * 0.15),
        ("support", "rainure_j8", 16.22 + 2 * 1),
        ("support", "rainure_jacdac", 9.53 + 2 * 1),
        ("support", "rainure_usb", 14),
        ("support", "creux", 11),
        ("support", "cuvette_profondeur", 1.6),
        ("support", "support_epaisseur", 13),
        ("support", "trou_pion", 4 + 2 * 0.1),
        ("support", "boutonniere_longueur", 4 + 2 * 0.1 + 2 * 2),
        ("poteau", "semelle_largeur", 44),
        ("poteau", "semelle_epaisseur", 8),
        ("poteau", "jonction_entraxe", 30),
        ("poteau", "vis_pied_entraxe_y", 20),
    ],
)
def test_cotes(cotes, plan, nom, attendu):
    assert cotes[plan][nom] == pytest.approx(attendu, abs=0.01)
