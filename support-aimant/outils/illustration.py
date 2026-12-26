"""Illustration du README : l'éprouvette montée, vue du côté du module puis du côté de l'aimant.

Usage, depuis la racine du dépôt : ~/venvs/build123d/bin/python support-aimant/outils/illustration.py
Produit images/eprouvette.svg.
"""

import sys
from pathlib import Path

from build123d import Align, Compound, ExportSVG, Pos, Rot, Text

RACINE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RACINE.parent), str(RACINE)]
from commun import ec30  # noqa: E402
from commun.exporter import fond_blanc  # noqa: E402
from commun.formes import boite, cylindre  # noqa: E402
from commun.plans import POLICE  # noqa: E402
from support_aimant import eprouvette as s  # noqa: E402
from support_aimant.parametres import PARAMS as P  # noqa: E402

DISTANCE = 30
longueur, largeur, epaisseur = P.jacdac
y, bout = P.circuit - P.pcb_epaisseur / 2, 14 - P.jacdac_recouvrement
fiche = boite(-bout - longueur, y - epaisseur / 2, P.axe - largeur / 2, longueur, epaisseur, largeur)
cable = boite(-bout - longueur - 22, y - 0.75, P.axe - 2.25, 22, 1.5, 4.5)
capteur = boite(-1.5, P.circuit, P.axe - 0.7, 3, 1, 1.4)
aimant = Pos(0, P.circuit + DISTANCE, P.axe) * Rot(-90, 0, 0) * cylindre(0, 0, 0, 5, 3)
pieces = [s.base(P), s.porte_module_pose(P), s.module_pose(P), capteur, fiche, cable, s.porte_aimant_pose(P, DISTANCE), aimant,
          *(s.sur_porte_module(P, ec30.picot(P, *t)) for t in P.trous_module)]
ensemble = Compound(children=[Compound(piece.solids()) for piece in pieces])

svg = ExportSVG(line_weight=0.2)
svg.add_layer("texte", line_weight=0.05, fill_color=(0, 0, 0))
x = 0
for titre, oeil in (("Le module, dans la fente A", (200, 190, 170)), ("L'aimant, derrière sa plaque", (230, 60, 210))):
    if x == 0:
        oeil = (190, 230, 170)
    visibles, _ = ensemble.project_to_viewport(oeil, (0, 0, 1), look_at=(0, 28, 10))
    cadre = Compound(children=list(visibles)).bounding_box()
    place = Pos(x - cadre.min.X, -cadre.min.Y, 0)
    svg.add_shape([place * arete for arete in visibles])
    svg.add_shape(Pos(x + cadre.size.X / 2, -4) * Text(titre, font_size=4.5, font=POLICE, align=(Align.CENTER, Align.MAX)),
                  layer="texte")
    x += cadre.size.X + 15
sortie = RACINE / "images" / "eprouvette.svg"
svg.write(str(sortie))
sortie.write_text(fond_blanc(sortie.read_text()))
