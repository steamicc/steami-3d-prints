"""Cotes du plan, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from support_debout.livrables import PARAMS, PLANS  # noqa: E402

ATTENDU = {"rainures_largeur": 52.18, "rainure_epaisseur": 1.9, "ouverture": 44, "place_des_composants": 5.85,
           "largeur": 90, "longueur": 87, "capteur_avant": 23.3, "capteur_axe": 23.25}


def test_cotes():
    assert PLANS["support"](PARAMS).cotes == pytest.approx(ATTENDU, abs=0.01)
