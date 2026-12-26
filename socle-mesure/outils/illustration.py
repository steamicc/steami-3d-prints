"""Illustration du README : le socle seul, avec la carte, puis avec l'écran anti-lueur.

Usage, depuis la racine du dépôt : ~/venvs/build123d/bin/python socle-mesure/outils/illustration.py
Produit images/socle-mesure.svg.
"""

import sys
from pathlib import Path

from build123d import Align, Compound, ExportSVG, Polygon, Pos, Text

RACINE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RACINE.parent), str(RACINE)]
from commun.exporter import fond_blanc  # noqa: E402
from commun.formes import cylindre, plaque  # noqa: E402
from commun.plans import POLICE  # noqa: E402
from socle_mesure import socle as s  # noqa: E402
from socle_mesure.parametres import PARAMS as P  # noqa: E402

socle = s.socle(P)
# contour allégé (un point sur huit) : le dessin reste lisible
carte = plaque(Polygon(*P.carte_contour[::8], align=None), -P.pcb_epaisseur, P.pcb_epaisseur)
carte += cylindre(0, 0, 0, 19.5, P.carte_dessus)
VUES = (
    ("Socle seul", [socle], (-170, -260, 230)),
    ("Carte posée", [socle, carte], (-170, -260, 230)),
    ("Avec l'écran anti-lueur, à droite", [socle, carte, s.panneau_pose(P)], (-170, -260, 230)),
)

svg = ExportSVG(line_weight=0.25)
svg.add_layer("texte", line_weight=0.05, fill_color=(0, 0, 0))
x = 0
for titre, pieces, oeil in VUES:
    ensemble = Compound(children=[Compound(piece.solids()) for piece in pieces])
    visibles, _ = ensemble.project_to_viewport(oeil, (0, 0, 1), look_at=(0, 5, 0))
    cadre = Compound(children=list(visibles)).bounding_box()
    place = Pos(x - cadre.min.X, -cadre.min.Y, 0)
    svg.add_shape([place * arete for arete in visibles])
    svg.add_shape(Pos(x + cadre.size.X / 2, -6) * Text(titre, font_size=7, font=POLICE, align=(Align.CENTER, Align.MAX)),
                  layer="texte")
    x += cadre.size.X + 20
sortie = RACINE / "images" / "socle-mesure.svg"
svg.write(str(sortie))
sortie.write_text(fond_blanc(sortie.read_text()))
