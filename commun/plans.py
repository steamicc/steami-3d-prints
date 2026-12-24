"""Plans cotés (cotes d'ajustement pour vérifier un tirage), avec la mise en plan de build123d.

Chaque plan donne des vues en coupe et des cotes calculées à partir des paramètres. Les valeurs des cotes
sont aussi relevées dans un dictionnaire (`Plan.cotes`), versionné à côté du SVG pour les tests.
"""

import math

from build123d import (
    Align,
    Draft,
    ExportSVG,
    ExtensionLine,
    Plane,
    Pos,
    Rot,
    Text,
    Unit,
    section,
)

POLICE = "Liberation Sans"
STYLE = Draft(font_size=3.0, font=POLICE, decimal_precision=2, display_units=False, unit=Unit.MM,
              arrow_length=2.5, line_width=0.25, extension_gap=1.0, pad_around_text=1.0)


def texte_cote(v):
    """Valeur en mm au centième (arrondi au demi supérieur), avec une virgule, sans zéros inutiles."""
    from decimal import ROUND_HALF_UP, Decimal

    centieme = Decimal(repr(float(v))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"{centieme:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def coupe_xy(piece, z):
    """Coupe horizontale de la pièce à la hauteur z, ramenée dans le plan z = 0."""
    return Pos(0, 0, -z) * section(piece, Plane.XY.offset(z))


def coupe_xz(piece, y):
    """Coupe verticale de la pièce dans le plan y, dessinée dans le plan du dessin avec (x, z) -> (x, y)."""
    plan = Plane(origin=(0, y, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    return Rot(-90, 0, 0) * Pos(0, -y, 0) * section(piece, plan)


class Plan:
    """Un plan : des contours, des cotes (relevées dans `cotes`) et des titres."""

    def __init__(self):
        self.contours = []
        self.annotations = []
        self.textes = []
        self.cotes = {}

    def contour(self, forme, dx=0, dy=0):
        self.contours.append(Pos(dx, dy, 0) * forme)

    def cote(self, a, b, decalage, nom, dx=0, dy=0):
        """Cote linéaire entre a et b, décalée de `decalage` du côté gauche de a -> b (droite si négatif).

        Le texte se lit toujours de gauche à droite ou de bas en haut. Une cote courte (< 8 mm) a son
        texte reporté au-delà de la ligne de cote, pour ne pas chevaucher les flèches.
        """
        longueur = math.dist(a, b)
        self.cotes[nom] = round(longueur, 2)
        angle = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        if angle > 90 or angle <= -90:  # cote qui va vers la gauche ou vers le bas : on la retourne
            a, b, decalage, angle = b, a, -decalage, angle - 180 if angle > 0 else angle + 180
        bord = [(a[0] + dx, a[1] + dy, 0), (b[0] + dx, b[1] + dy, 0)]
        courte = longueur < 8
        # ExtensionLine décale du côté droit de a -> b pour un offset positif
        self.annotations.append(ExtensionLine(border=bord, offset=-decalage, draft=STYLE,
                                              label=" " if courte else texte_cote(longueur)))
        if courte:
            u = ((b[0] - a[0]) / longueur, (b[1] - a[1]) / longueur)
            gauche = (-u[1], u[0])
            ecart = decalage + (3.5 if decalage >= 0 else -3.5)
            x = (a[0] + b[0]) / 2 + dx + gauche[0] * ecart
            y = (a[1] + b[1]) / 2 + dy + gauche[1] * ecart
            texte = Text(texte_cote(longueur), font_size=STYLE.font_size, font=POLICE)
            self.textes.append(Pos(x, y) * Rot(0, 0, angle) * texte)

    def diametre(self, centre, d, angle, nom, dx=0, dy=0, decalage=None):
        """Cote de diamètre reportée hors du cercle : cote linéaire entre deux points opposés, préfixe « Ø »."""
        self.cotes[nom] = round(d, 2)
        a = math.radians(angle)
        u = (math.cos(a) * d / 2, math.sin(a) * d / 2)
        bord = [(centre[0] - u[0] + dx, centre[1] - u[1] + dy, 0), (centre[0] + u[0] + dx, centre[1] + u[1] + dy, 0)]
        ecart = d / 2 + 6 if decalage is None else decalage
        self.annotations.append(ExtensionLine(border=bord, offset=ecart, draft=STYLE, label=f"Ø {texte_cote(d)}"))

    def titre(self, x, y, texte, taille=5):
        self.textes.append(Pos(x, y) * Text(texte, font_size=taille, font=POLICE, align=(Align.MIN, Align.MIN)))

    def axe_optique(self, x=0, y=0, longueur=6):
        from build123d import Line

        self.annotations.append(Line((x - longueur, y), (x + longueur, y)))
        self.annotations.append(Line((x, y - longueur), (x, y + longueur)))
        self.textes.append(Pos(x + 1, y + 1) * Text("axe optique", font_size=2.2, font=POLICE,
                                                    align=(Align.MIN, Align.MIN)))

    def releve(self):
        """Cotes et empreinte des coupes dessinées (aire et centre de chaque face), pour les tests."""
        faces = []
        for forme in self.contours:
            for face in forme.faces():
                c = face.center()
                faces.append([round(face.area, 1), round(c.X, 2), round(c.Y, 2)])
        return {"cotes": self.cotes, "contours": sorted(faces)}

    def ecrire(self, chemin):
        svg = ExportSVG(unit=Unit.MM, line_weight=0.3)
        svg.add_layer("contours", line_weight=0.3, line_color=(0, 0, 0))
        svg.add_layer("cotes", line_weight=0.2, line_color=(0, 0, 0), fill_color=(0, 0, 0))
        svg.add_layer("textes", line_weight=0.05, line_color=(0, 0, 0), fill_color=(0, 0, 0))
        for forme in self.contours:
            svg.add_shape(forme, layer="contours")
        for forme in self.annotations:
            svg.add_shape(forme, layer="cotes")
        for forme in self.textes:
            svg.add_shape(forme, layer="textes")
        svg.write(str(chemin))
