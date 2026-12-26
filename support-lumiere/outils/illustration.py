"""Illustration du README : le support à plat, avec la feuille blanche, puis incliné.

Usage, depuis la racine du dépôt : ~/venvs/build123d/bin/python support-lumiere/outils/illustration.py
Produit images/support-lumiere.svg.
"""

import sys
from pathlib import Path

from build123d import Align, Compound, ExportSVG, Pos, Text

RACINE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RACINE.parent), str(RACINE)]
from commun import ec30  # noqa: E402
from commun.exporter import fond_blanc  # noqa: E402
from commun.formes import boite  # noqa: E402
from commun.plans import POLICE  # noqa: E402
from support_lumiere import support as s  # noqa: E402
from support_lumiere.parametres import PARAMS as P  # noqa: E402

support = s.support(P)
x, y = ec30.trou(P, 2, 2)
module = s.module_pose(P) + boite(x - 1.5, y - 1, P.picot_collerette[1] + P.pcb_epaisseur, 3, 2, 1)  # élément sensible
longueur, largeur, epaisseur = P.jacdac
z = P.picot_collerette[1] + P.pcb_epaisseur / 2
bout = 14 - P.jacdac_recouvrement
fiche = boite(bout, -largeur / 2, z - epaisseur / 2, longueur, largeur, epaisseur)
cable = boite(bout + longueur, -P.jacdac_cable[0] / 2, z - P.jacdac_cable[1] / 2, 32, *P.jacdac_cable)
picots = [ec30.picot(P, *t) for t in P.trous_module]
cales = [ec30.picot(P, *t) for t in P.trous_feuille]
feuille = boite(-25, -25, P.picot_collerette[1] + P.picot_teton[1] + 0.4, 50, 50, 0.2)
nu = [support, module, fiche, cable, *picots]
VUES = (
    ("À plat", nu, Pos(0, 0, P.hauteur)),
    ("À plat, sous une feuille blanche", [*nu, *cales, feuille], Pos(0, 0, P.hauteur)),
    ("Incliné, face à la pièce", nu, s.incline(P)),
)

svg = ExportSVG(line_weight=0.25)
svg.add_layer("texte", line_weight=0.05, fill_color=(0, 0, 0))
x = 0
for titre, pieces, pose in VUES:
    ensemble = Compound(children=[Compound((pose * piece).solids()) for piece in pieces])
    visibles, _ = ensemble.project_to_viewport((-120, -220, 170), (0, 0, 1), look_at=(0, 0, 20))
    cadre = Compound(children=list(visibles)).bounding_box()
    place = Pos(x - cadre.min.X, -cadre.min.Y, 0)
    svg.add_shape([place * arete for arete in visibles])
    svg.add_shape(Pos(x + cadre.size.X / 2, -5) * Text(titre, font_size=5, font=POLICE, align=(Align.CENTER, Align.MAX)),
                  layer="texte")
    x += cadre.size.X + 15
sortie = RACINE / "images" / "support-lumiere.svg"
svg.write(str(sortie))
sortie.write_text(fond_blanc(sortie.read_text()))
