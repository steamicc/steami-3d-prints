"""Paramètres de l'établi Jacdac (mm). Repère d'un bloc : coin avant gauche en (0, 0), z = 0 sur le dessus de la table.

Le tiroir s'ouvre vers -Y. Cotes choisies au dessin, à confirmer avec l'éprouvette, sauf celles de ParamsEC30.
"""

from dataclasses import dataclass, replace

from commun.parametres import ParamsCarte, ParamsEC30


@dataclass(frozen=True)
class ParamsEtabli(ParamsEC30, ParamsCarte):
    # --- Bloc ----------------------------------------------------------------------------
    grille: tuple = (16, 17)
    grille_origine: tuple = (5, 5)  # à un demi-pas des bords : le pas continue d'un bloc à l'autre
    jeu_bloc: float = 0.1  # retrait de chaque face : 0,2 entre deux blocs
    paroi_cote: float = 5
    paroi_arriere: float = 4.5
    coin: float = 2  # rayon des coins
    chanfrein_dessus: float = 0.4  # première couche : son pied d'éléphant écarterait les blocs
    nervure: tuple = (2, 5)  # sous la table : largeur, hauteur
    nervure_pas: float = 20
    garde: float = 1.4  # sous le tiroir
    glissiere: tuple = (4, 1)  # rebord qui porte le tiroir : saillie, épaisseur au bout ; le dessus est à 45°
    pied: tuple = (3.6, 2.6, 1.5)  # diamètres en haut et en bas, hauteur : entre dans la grille du bloc du dessous

    # --- Joint : rainures en queue d'aronde, et clé ----------------------------------------
    queue: tuple = (6, 2.8)  # largeur à la surface, profondeur ; flancs à 30°
    queues_cote: tuple = (30, 140)  # depuis l'avant ; symétriques, comme celles de l'arrière
    queues_arriere: tuple = (40, 120)
    jeu_cle: float = 0.1
    cle_serrage: tuple = (0.2, 6)  # arêtes qui serrent la clé dans un des deux blocs : saillie, longueur

    # --- Tiroir --------------------------------------------------------------------------
    tiroir_utile: float = 25  # hauteur intérieure : supposition, à remplacer par le module le plus haut
    tiroir_fond: float = 1.6
    tiroir_paroi: float = 2
    tiroir_facade: float = 2.5
    tiroir_conge: float = 3  # à l'intérieur, à 45° : garde la matière derrière le biseau de la glissière
    jeu_tiroir: float = 0.5  # par côté
    jeu_fond: float = 0.5  # derrière les butées
    jeu_haut: float = 1
    prise: tuple = (30, 12)  # échancrure de la façade : largeur, profondeur
    bosse: tuple = (0.4, 6, 8)  # cran : saillie, longueur, hauteur ; la saillie reste entre jeu_tiroir / 2 et jeu_tiroir
    cran_y: float = 30  # bosse du bloc
    ouverture: float = 100  # course jusqu'au second cran

    # --- Cloisons --------------------------------------------------------------------------
    cloison_longue: float = 3  # épaisseurs
    cloison_courte: float = 1.6
    rainure_cloison: float = 0.8  # profondeur
    jeu_cloison: float = 0.2

    # --- Carte dans son plateau --------------------------------------------------------------
    pions_carte: tuple = ((65, 5), (10, 5))  # 55 d'entraxe : le premier dans la grille, le second dans un trou de plus
    pion_carte: tuple = (4, 3)  # diamètre, hauteur : les pions du banc (ParamsLogement.pion)
    pion_fente: tuple = (0.8, 2)
    pion_serrage: float = 0.05  # moitié de serrage_tige : sa fente, plus courte que celle d'un picot, plie moins
    chanfrein_tiroir: float = 0.8  # arête arrière du haut : un tiroir incliné passe sous les nervures

    # --- Grandeurs dérivées ------------------------------------------------------------------
    @property
    def largeur(self):
        return self.grille[0] * self.grille_pas

    @property
    def profondeur(self):
        return self.grille[1] * self.grille_pas

    @property
    def z_tiroir(self):
        """Dessous, fond et haut du tiroir."""
        haut = -self.table_epaisseur - self.nervure[1] - self.jeu_haut
        fond = haut - self.tiroir_utile
        return fond - self.tiroir_fond, fond, haut

    @property
    def hauteur(self):
        return self.garde - self.z_tiroir[0]

    @property
    def cran_ecart(self):
        """Du milieu d'une bosse à l'autre, tiroir fermé : 0,2 de plus que l'écart où elles se touchent."""
        h, longueur, _ = self.bosse
        if not self.jeu_tiroir / 2 < h < self.jeu_tiroir:
            raise ValueError("bosse du cran : saillie hors de jeu_tiroir / 2 à jeu_tiroir")
        return longueur / 3 * (1 + (2 * h - self.jeu_tiroir) / h) + 0.2

    @property
    def interieur(self):
        """Faces intérieures des parois du bloc : x gauche, x droite, y arrière."""
        x = self.jeu_bloc + self.paroi_cote
        return x, self.largeur - x, self.profondeur - self.jeu_bloc - self.paroi_arriere

    @property
    def tiroir_interieur(self):
        """Creux du tiroir : x0, x1, y0, y1.

        Sa profondeur finit par 7 : les cloisons courtes ont alors la même longueur contre une paroi et entre deux longues.
        """
        x0, x1, y1 = self.interieur
        bord = self.jeu_tiroir + self.tiroir_paroi
        avant = self.jeu_bloc + self.tiroir_facade
        place = y1 - self.jeu_fond - self.tiroir_paroi - avant
        return x0 + bord, x1 - bord, avant, avant + (place - 7) // 10 * 10 + 7


PARAMS = ParamsEtabli()
# bloc miniature : mêmes jeux et mêmes parois, 7 × 5 trous, pour recevoir aussi les deux pions du plateau de carte.
# Son tiroir est environ neuf fois plus raide que le vrai (calcul du 2026-12-24) : le cran y est moins saillant
EPROUVETTE = replace(PARAMS, grille=(7, 5), tiroir_utile=12, prise=(20, 6), queues_cote=(25,), queues_arriere=(35,),
                     cran_y=14, ouverture=14, bosse=(0.3, 6, 8))
