"""Cotes des plans, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from table_jacdac.livrables import PARAMS, PLANS  # noqa: E402


@pytest.fixture(scope="module")
def cotes():
    return {nom: fabriquer(PARAMS).cotes for nom, fabriquer in PLANS.items()}


@pytest.mark.parametrize(
    ("plan", "nom", "attendu"),
    [
        ("table-jacdac", "grille_pas", 10),
        ("table-jacdac", "trou_tige", 4 + 2 * 0.1),  # trou 3 de l'éprouvette (2026-12-22)
        ("table-jacdac", "table_epaisseur", 4),
        ("table-jacdac", "hauteur", 13),
    ],
)
def test_cotes(cotes, plan, nom, attendu):
    assert cotes[plan][nom] == pytest.approx(attendu, abs=0.01)
