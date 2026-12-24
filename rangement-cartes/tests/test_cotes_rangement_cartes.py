"""Cotes des plans, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from rangement_cartes.livrables import PARAMS, PLANS  # noqa: E402


@pytest.fixture(scope="module")
def cotes():
    return {nom: fabriquer(PARAMS).cotes for nom, fabriquer in PLANS.items()}


@pytest.mark.parametrize(
    ("plan", "nom", "attendu"),
    [
        ("plateau-carte", "plateau_epaisseur", 13),
        ("plateau-carte", "pion_pile", 4),
        ("plateau-carte", "traverse", 60 - (30.54 + 18.5 + 1)),
        ("plateau-carte", "passage_cable", 5.5),
        ("plateau-carte", "rebord_epaisseur", 2.5),
    ],
)
def test_cotes(cotes, plan, nom, attendu):
    assert cotes[plan][nom] == pytest.approx(attendu, abs=0.01)
