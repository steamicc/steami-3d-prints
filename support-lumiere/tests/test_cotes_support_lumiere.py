"""Cotes du plan, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from support_lumiere.livrables import PARAMS, PLANS  # noqa: E402


def test_cotes():
    assert PLANS["support"](PARAMS).cotes == pytest.approx(
        {"longueur": 90, "largeur": 54, "trous_module": 20, "trous_feuille": 40, "diametre_trou": 4.2,
         "fente_longueur": 13, "bord_a_fente": 7.5, "hauteur": 40, "pieds": 43.28}, abs=0.01)
