"""Livrables de tous les objets : STL, STEP et plans versionnés à jour. Un nouvel objet est testé sans rien ajouter ici."""

import json
import subprocess
import sys

import pytest

pytest.importorskip("build123d")

from build123d import import_step  # noqa: E402

from commun.exporter import exporter_stl, fond_blanc  # noqa: E402
from commun.lecture_stl import mesures_stl, triangles_tries  # noqa: E402
from commun.objets import OBJETS, RACINE, livrables, paquet  # noqa: E402
from commun.plans import texte_cote  # noqa: E402

PIECES = [(objet, nom) for objet in OBJETS for nom in livrables(objet).PIECES]
PLANS = [(objet, nom) for objet in OBJETS for nom in livrables(objet).PLANS]
PERIME = "périmé : lancer python -m commun.exporter"


def test_objets_trouves():
    assert {"support-photo", "rangement-cartes", "table-jacdac"} <= set(OBJETS)


@pytest.mark.parametrize("objet", list(OBJETS))
def test_dossier_complet(objet):
    # mêmes dossiers partout, et aucun fichier généré oublié après un renommage ou un retrait
    dossier, module = OBJETS[objet], livrables(objet)
    assert (dossier / "README.md").is_file()
    assert {f.stem for f in (dossier / "stl").glob("*.stl")} == set(module.PIECES)
    assert {f.stem for f in (dossier / "step").glob("*.step")} == set(module.PIECES)
    assert {f.stem for f in (dossier / "plans").glob("*.svg")} == set(module.PLANS)
    assert {f.name for f in (dossier / "plans").glob("*.json")} == {f"{nom}.cotes.json" for nom in module.PLANS}


@pytest.mark.parametrize("objet", list(OBJETS))
def test_modele_independant_des_autres_objets(objet):
    # un objet ne s'appuie que sur commun/ : il se modifie, ou se retire, sans toucher aux autres
    autres = [paquet(o) for o in OBJETS if o != objet]
    code = (f"import sys, commun; from commun.objets import livrables; livrables({objet!r}); "
            f"print([m for m in {autres!r} if m in sys.modules])")
    sortie = subprocess.run([sys.executable, "-c", code], cwd=RACINE, capture_output=True, text=True, check=True).stdout
    assert sortie.strip() == "[]"


@pytest.mark.parametrize(("objet", "nom"), PLANS)
def test_plans_a_jour(objet, nom):
    # le relevé contient les cotes et l'empreinte des coupes dessinées (aire et centre de chaque face) :
    # un creux déplacé sans changer de cote est vu aussi
    module, dossier = livrables(objet), OBJETS[objet] / "plans"
    versionne = json.loads((dossier / f"{nom}.cotes.json").read_text())
    assert versionne == module.PLANS[nom](module.PARAMS).releve(), f"plan {PERIME} --plans"
    svg = (dossier / f"{nom}.svg").read_text()
    assert "<path" in svg
    assert 'fill="white"' in svg


@pytest.mark.parametrize(("objet", "nom"), PIECES)
def test_step_a_jour(objet, nom):
    module = livrables(objet)
    piece = module.PIECES[nom](module.PARAMS)
    lu = import_step(str(OBJETS[objet] / "step" / f"{nom}.step"))
    assert lu.volume == pytest.approx(piece.volume, rel=1e-6), f"STEP {PERIME} --step"
    # un creux déplacé ne change ni le volume ni la boîte : on mesure la différence symétrique
    assert (piece - lu).volume + (lu - piece).volume < 1e-3, f"STEP {PERIME} --step"


@pytest.fixture(scope="module")
def stl_regeneres(tmp_path_factory):
    dossier = tmp_path_factory.mktemp("stl")
    for objet in OBJETS:
        exporter_stl(objet, dossier / objet)
    return dossier


@pytest.mark.parametrize(("objet", "nom"), PIECES)
def test_stl_a_jour(objet, nom, stl_regeneres):
    chemin, versionne = stl_regeneres / objet / f"{nom}.stl", OBJETS[objet] / "stl" / f"{nom}.stl"
    regenere, attendu = triangles_tries(chemin), triangles_tries(versionne)
    if len(regenere) == len(attendu) and (regenere == attendu).all():
        return
    # même solide découpé autrement : le maillage d'OCCT bascule parfois d'une machine à l'autre
    assert len(regenere) == len(attendu), f"STL {PERIME} --stl"
    assert mesures_stl(chemin) == pytest.approx(mesures_stl(versionne), rel=1e-7, abs=1e-6), f"STL {PERIME} --stl"


def test_texte_cote():
    # au centième, arrondi au demi supérieur, avec une virgule, sans zéros inutiles
    assert texte_cote(12.345) == "12,35"
    assert texte_cote(2.675) == "2,68"
    assert texte_cote(30) == "30"
    assert texte_cote(9.6) == "9,6"


def test_fond_blanc():
    svg = '<svg width="10mm" height="5mm" viewBox="-1.5e+01  -2 10 5" xmlns="x">\n<g></g></svg>'
    assert '<rect x="-1.5e+01" y="-2" width="10" height="5" fill="white"/>' in fond_blanc(svg)
