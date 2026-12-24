"""Illustration du README : l'éprouvette montée, en pile, et vue de dessous avec sa clé.

Usage, depuis la racine du dépôt : ~/venvs/build123d/bin/python etabli-jacdac/outils/illustration.py
Produit images/eprouvette.svg.
"""

import sys
from pathlib import Path

from build123d import Align, Compound, ExportSVG, Pos, Text

RACINE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RACINE.parent), str(RACINE)]
from commun import ec30  # noqa: E402
from commun.exporter import fond_blanc  # noqa: E402
from commun.plans import POLICE  # noqa: E402
from etabli_jacdac import bloc as b  # noqa: E402
from etabli_jacdac import tiroir as t  # noqa: E402
from etabli_jacdac.parametres import EPROUVETTE as P  # noqa: E402

bloc = b.bloc(P)
y = t.rangees(P)[1]
tiroir = [t.tiroir(P), t.cloison_longue_posee(P, y), t.cloison_courte_posee(P, t.colonnes(P)[2], P.tiroir_interieur[2], y, 2)]
ouvert = [Pos(0, -32, 0) * piece for piece in tiroir]
picots = [ec30.picot(P, c, r) for c, r in ((1, 1), (3, 3))]
voisin = Pos(P.largeur, 0, 0)
VUES = (
    ("Côte à côte, tiroir tiré", [bloc, voisin * bloc, *ouvert, *picots], (-150, -330, 260)),
    ("En pile", [bloc, tiroir[0], Pos(0, 0, P.hauteur) * bloc], (-150, -330, 160)),
    ("De dessous : pieds, glissière et clé", [bloc, voisin * bloc, b.cles_posees(P)[0]], (-60, -200, -330)),
)

svg = ExportSVG(line_weight=0.25)
svg.add_layer("texte", line_weight=0.05, fill_color=(0, 0, 0))
x = 0
for titre, pieces, oeil in VUES:
    ensemble = Compound(children=[Compound(piece.solids()) for piece in pieces])
    visibles, _ = ensemble.project_to_viewport(oeil, (0, 0, 1), look_at=(P.largeur / 2, P.profondeur / 2, -10))
    cadre = Compound(children=list(visibles)).bounding_box()
    place = Pos(x - cadre.min.X, -cadre.min.Y, 0)
    svg.add_shape([place * arete for arete in visibles])
    texte = Text(titre, font_size=6, font=POLICE, align=(Align.CENTER, Align.MAX))
    svg.add_shape(Pos(x + cadre.size.X / 2, -6) * texte, layer="texte")
    x += cadre.size.X + 20
sortie = RACINE / "images" / "eprouvette.svg"
svg.write(str(sortie))
sortie.write_text(fond_blanc(sortie.read_text()))
