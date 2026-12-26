"""Illustration du README : le support seul, la carte vue de devant, puis vue de derrière.

Usage, depuis la racine du dépôt : ~/venvs/build123d/bin/python support-debout/outils/illustration.py
Produit images/support-debout.svg.
"""

import math
import sys
from pathlib import Path

from build123d import Align, Compound, ExportSVG, Polygon, Pos, Text

RACINE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RACINE.parent), str(RACINE)]
from commun.exporter import fond_blanc  # noqa: E402
from commun.formes import boite, cylindre, plaque  # noqa: E402
from commun.plans import POLICE  # noqa: E402
from support_debout import support as s  # noqa: E402
from support_debout.parametres import PARAMS as P  # noqa: E402



def alleger(points, ecart=0.25):
    """Contour sans les points qui s'écartent de moins de `ecart` de la ligne (Douglas-Peucker) : le dessin reste lisible."""
    (xa, ya), (xb, yb) = points[0], points[-1]
    longueur = math.dist(points[0], points[-1])
    ecarts = [abs((xb - xa) * (y - ya) - (yb - ya) * (x - xa)) / longueur for x, y in points]
    i = max(range(len(points)), key=ecarts.__getitem__)
    if ecarts[i] < ecart:
        return [points[0], points[-1]]
    return alleger(points[:i + 1], ecart)[:-1] + alleger(points[i:], ecart)


support = s.support(P)
carte = plaque(Polygon(*alleger(P.carte_contour), align=None), -P.pcb_epaisseur, P.pcb_epaisseur)
carte += cylindre(0, 0, 0, 19.5, P.carte_dessus)
for x, y in (P.bouton_a_gerber, P.bouton_b_gerber, P.menu_gerber):
    carte += cylindre(x, y, 0, 1.7, P.bouton_sommet)
carte += boite(P.croix_gerber[0] - 1, P.croix_gerber[1] - 1, 0, 2, 2, P.croix_manche[2])
x, y = P.capteur_gerber
carte += boite(x - 1.25, y - 2.45, 0, 2.5, 4.9, P.capteur_sommet)
carte = s.dresser(P, carte)
DEVANT, DERRIERE = (130, -260, 130), (170, 260, 150)
VUES = (("Support seul", [support], DEVANT), ("Carte en place", [support, carte], DEVANT),
        ("Vue de derrière", [support, carte], DERRIERE))

svg = ExportSVG(line_weight=0.25)
svg.add_layer("texte", line_weight=0.05, fill_color=(0, 0, 0))
x = 0
for titre, pieces, oeil in VUES:
    ensemble = Compound(children=[Compound(piece.solids()) for piece in pieces])
    visibles, _ = ensemble.project_to_viewport(oeil, (0, 0, 1), look_at=(0, 15, 35))
    cadre = Compound(children=list(visibles)).bounding_box()
    place = Pos(x - cadre.min.X, -cadre.min.Y, 0)
    svg.add_shape([place * arete for arete in visibles])
    svg.add_shape(Pos(x + cadre.size.X / 2, -5) * Text(titre, font_size=6, font=POLICE, align=(Align.CENTER, Align.MAX)),
                  layer="texte")
    x += cadre.size.X + 18
sortie = RACINE / "images" / "support-debout.svg"
svg.write(str(sortie))
sortie.write_text(fond_blanc(sortie.read_text()))
