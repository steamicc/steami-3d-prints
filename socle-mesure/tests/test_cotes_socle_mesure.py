"""Cotes des plans, comparées aux valeurs attendues."""

import pytest

pytest.importorskip("build123d")

from socle_mesure.livrables import PARAMS, PLANS  # noqa: E402

ATTENDU = {
    "socle": {"largeur": 130, "longueur": 147, "logement_micro_bit": 52.2, "logement_epaisseur": 2.7,
              "logement_largeur": 14.3, "logements_entraxe": 90},
    "ecran-anti-lueur": {"longueur": 150, "hauteur": 92, "languettes_entraxe": 90, "languette_largeur": 14,
                         "languette_longueur": 12.5, "encoche": 7},
}


@pytest.mark.parametrize("plan", list(ATTENDU))
def test_cotes(plan):
    cotes = PLANS[plan](PARAMS).cotes
    assert {nom: cotes[nom] for nom in ATTENDU[plan]} == pytest.approx(ATTENDU[plan], abs=0.01)
