"""Cotes des plans, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from support_aimant.livrables import PARAMS, PLANS  # noqa: E402

ATTENDU = {
    "eprouvette-base": {"largeur": 54.2, "longueur": 87.3, "fente_longueur": 36.2, "fente_module": 4.2,
                        "fente_aimant": 2.6, "a_vers_10": 17.6, "10_vers_60": 50},
    "eprouvette-porte-module": {"largeur": 36, "hauteur": 40, "trous_x": 20, "trous_y": 20, "diametre_trou": 4.2},
}


@pytest.mark.parametrize("plan", list(ATTENDU))
def test_cotes(plan):
    assert PLANS[plan](PARAMS).cotes == pytest.approx(ATTENDU[plan], abs=0.01)
