"""Cotes du plan, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from support_ecran.livrables import PARAMS, PLANS  # noqa: E402


@pytest.fixture(scope="module")
def cotes():
    return PLANS["support-ecran"](PARAMS).cotes


@pytest.mark.parametrize(
    ("nom", "attendu"),
    [
        ("largeur", 39),
        ("longueur", 45.045),
        ("logement_ecran", 36),
        ("creux", 33.8),
        ("trous_avant_x", 28.02),
        ("trous_languette_x", 17.4),
        ("trous_y", 32.75),
        ("trou_diametre", 2.9),
        ("epaisseur", 5.7),
        ("fond_ecran", 3.75),
    ],
)
def test_cotes(cotes, nom, attendu):
    assert cotes[nom] == pytest.approx(attendu, abs=0.01)
