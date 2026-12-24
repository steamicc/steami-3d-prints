"""Illustration du README : l'éprouvette et ses capuchons en place, vus de face et de l'arrière.

Usage, depuis la racine du dépôt : ~/venvs/build123d/bin/python boitier/outils/illustration.py
Produit images/eprouvette.svg.
"""

import sys
from pathlib import Path

from build123d import Align, Compound, ExportSVG, Pos, Text

RACINE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RACINE.parent), str(RACINE)]
from boitier.capuchons import poses  # noqa: E402
from boitier.facade import eprouvette_facade  # noqa: E402
from boitier.parametres import PARAMS as P  # noqa: E402
from commun.exporter import fond_blanc  # noqa: E402
from commun.plans import POLICE  # noqa: E402

VUES = (("Face avant", (30, -170, 170)), ("Face arrière, côté carte", (-30, -170, -170)))

svg = ExportSVG(line_weight=0.25)
svg.add_layer("texte", line_weight=0.05, fill_color=(0, 0, 0))
ensemble = Compound(children=[eprouvette_facade(P), *(Compound(c.solids()) for c in poses(P).values())])
for i, (titre, oeil) in enumerate(VUES):
    visibles, _ = ensemble.project_to_viewport(oeil, (0, 1, 0), look_at=(0, -44, 4))
    dessin = Compound(children=list(visibles))
    place = Pos(68 * i - dessin.bounding_box().center().X, 0, 0)
    svg.add_shape([place * arete for arete in visibles])
    svg.add_shape(Pos(68 * i, 24) * Text(titre, font_size=4, font=POLICE, align=(Align.CENTER, Align.MIN)), layer="texte")
sortie = RACINE / "images" / "eprouvette.svg"
svg.write(str(sortie))
sortie.write_text(fond_blanc(sortie.read_text()))
