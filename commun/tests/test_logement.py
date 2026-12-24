"""Format du logement : le même pour tous les objets qui s'y posent, avec ses vérifications."""

from dataclasses import replace

import pytest

pytest.importorskip("build123d")

from commun.logement import verifier_logement  # noqa: E402
from commun.objets import OBJETS, livrables  # noqa: E402
from commun.parametres import ParamsCarte, ParamsLogement  # noqa: E402

P = ParamsLogement()


@pytest.mark.parametrize("objet", list(OBJETS))
def test_un_objet_ne_redefinit_pas_une_cote_commune(objet):
    # sinon une pièce cesserait d'aller sur la carte ou dans le socle ; un objet ajoute ses cotes, sans changer celles-ci
    p = livrables(objet).PARAMS
    base = ParamsLogement if isinstance(p, ParamsLogement) else ParamsCarte
    communes = {nom: getattr(base(), nom) for nom in base.__dataclass_fields__}
    assert {nom: getattr(p, nom) for nom in communes} == communes


@pytest.mark.parametrize(
    ("variante", "message"),
    [
        ({"carte_dessous": 12}, "creux sous la carte trop profond"),
        ({"logement_x_max": 30}, "logement trop étroit"),
    ],
)
def test_verifications(variante, message):
    verifier_logement(P)
    with pytest.raises(ValueError, match=message):
        verifier_logement(replace(P, **variante))
