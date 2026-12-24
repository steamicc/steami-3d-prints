"""Paramètres de la potence photo (mm). Sources : ../releves.md et ../../commun/releves.md.

Repère : origine sur l'axe optique au niveau du dessus du circuit de la carte ; +X de l'objectif vers
la patte de la tête (vers le montant) ; +Z en haut.
"""

from dataclasses import dataclass

from commun.parametres import ParamsLogement


@dataclass(frozen=True)
class ParamsPotence(ParamsLogement):
    # --- Hauteur ---------------------------------------------------------------------------
    objectif_carte: float = 116  # face vitrée de l'objectif -> dessus du circuit, avec la cale nominale
    # (objectif à 120 mm de la table, V1c posée : circuit à ~4 mm = 10 - 6 du support d'écran)
    marge_cale: float = 3  # la potence est dessinée plus basse d'autant ; la cale nominale la compense
    cale_epaisseur: float = 0  # cale glissée sous la tête (0 à 5 mm) : sert au calcul de la vis

    # --- Tête de la caméra (pied à coulisse, 2026-11-30) ------------------------------------
    tete_longueur: float = 100.06
    tete_largeur: float = 49.76
    tete_epaisseur: float = 17.08  # corps seul, sans l'anneau
    anneau_diametre: float = 47.74
    anneau_saillie: float = 23.87 - 17.08  # l'anneau dépasse sous la face du corps (corps + anneau - corps)

    # --- Patte de fixation (pied à coulisse, 2026-11-30) -----------------------------------
    patte_largeur: float = 16.39
    patte_longueur: float = 40.76  # depuis le corps
    patte_epaisseur: float = 7.48  # partie percée, affleure la face des boutons
    patte_decalage: float = 0  # choix : patte centrée sur le corps (photo du dessous)
    patte_lamage: float = 4.5  # profondeur du lamage (Ø 8,8) : la vis ne serre que le reste de la patte
    trou_diametre: float = 5.5
    cable_passage: float = 12  # largeur du passage du câble dans le pont du plateau
    fenetre_patte: float = 20.18  # partie épaisse de la patte (fenêtre du câble), depuis le corps
    patte_epaisseur_fenetre: float = 16.84  # épaisseur de cette partie : elle passe à 0,24 mm du plateau sans cale
    jeu_sous_patte: float = 1  # plateau creusé sous cette partie
    reglage_patte: float = 1.5  # trou de patte oblong : ±1,5 mm selon X
    jeu_fenetre: float = 1.5  # jeu entre la partie épaisse de la patte et le plot

    # --- Empreinte -------------------------------------------------------------------------
    jeu_tete: float = 0.5
    plateau_epaisseur: float = 5
    bord_hauteur: float = 9  # reste >= 4 mm de bord avec la cale de 5 mm
    bord_epaisseur: float = 2.4

    # --- Visserie M5 -----------------------------------------------------------------------
    ecrou_plats: float = 8
    ecrou_epaisseur: float = 4
    jeu_ecrou: float = 0.3
    ecrou_profondeur: float = 3  # matière entre le dessus du plot et l'écrou
    vis_longueur: float = 25  # sous tête : M5 × 25 (patte avec la cale de 5 mm, et jonction)
    jonction_entraxe: float = 30  # 2 vis M5 bras -> montant, de part et d'autre de la patte
    jonction_largeur: float = 44  # largeur du plot et du dessus du montant (Y)

    # --- Socle et poteau -------------------------------------------------------------------
    fond_epaisseur: float = 3
    socle_epaisseur: float = 16  # fond_epaisseur sous le support interchangeable
    boussole: float = 20  # repère : boussole bouton Ø 20 (cote nominale, à mesurer à réception)
    niveau: tuple = (32, 7)  # repère : niveau à bulle 32 × 7, couché selon X (cote nominale)
    reperes_hauteur: tuple = (8, 7)  # estimation : hauteur de la boussole et du niveau (à mesurer à réception)
    reperes_profondeur_choisie: tuple | None = None  # profondeur des creux, si elle diffère de reperes_hauteur
    reperes_x: tuple = (41, -25)  # centres de la boussole et du niveau, dans la bande du bas du champ
    jeu_repere: float = 0.15
    magnetometre_gerber: tuple = (2.5, 0)  # U9 (pick and place de la V1c) : aucune vis à moins de magnetometre_distance
    magnetometre_distance: float = 60
    reperes_cadrage: float = 116  # objectif -> circuit pour placer les repères (cadrage nominal, cale de 3 mm)
    nervure: tuple = (30, 40, 5)  # longueur, hauteur, épaisseur des renforts du montant
    jonction_lamage: tuple = (10, 10)  # diamètre, profondeur du lamage des vis de jonction
    jonction_ecrou_profondeur: float = 4  # matière entre le dessus du montant et l'écrou
    semelle_epaisseur: float = 8  # semelle du poteau, emboîtée dans le socle
    empreinte_profondeur: float = 5  # empreinte de la semelle dans le dessus du socle
    jeu_semelle: float = 0.2
    semelle_rayon: float = 1  # arêtes verticales de la semelle (coins de l'empreinte)
    socle_arriere: float = 4  # socle prolongé derrière le poteau pour fermer l'empreinte
    vis_pied_longueur: float = 25  # M5 × 25 par le dessous du socle, comme les autres vis
    pied_lamage: tuple = (10, 6)  # diamètre, profondeur des lamages sous le socle (tête de 5 mm + affaissement du pont)
    pied_vis_ecart: float = 10  # vis à ±10 mm de l'axe de la patte (Y)
    pied_vis_recul: tuple = (5.5, 6.5)  # rangées de vis : depuis la face avant, depuis la face arrière du montant
    pied_trou_profondeur: float = 24  # trou borgne des vis du pied, depuis 1 mm sous la semelle (poteau du premier tirage)
    ecrou_pied_hauteur: float = 3  # matière sous l'écrou, dans la semelle
    semelle_chanfrein: float = 0.5  # chanfrein du dessous de la semelle (pied d'éléphant)

    # --- Champ de la caméra ----------------------------------------------------------------
    champ_ref: tuple = (140.6, 105.4)  # mesuré à champ_ref_distance de l'objectif
    champ_ref_distance: float = 119
    cale_max: float = 5
    marge_champ: float = 3

    # --- Grandeurs dérivées --------------------------------------------------------------
    @property
    def tete_rayon(self):  # bout arrondi, opposé à la patte
        return self.tete_largeur / 2

    @property
    def objectif_depuis_bout(self):  # choix : anneau concentrique au bout arrondi (photo du dessous)
        return self.tete_rayon

    @property
    def ouverture_anneau(self):
        return self.anneau_diametre + 3

    @property
    def trou_depuis_bout(self):  # bord du trou à 5,02 du bout libre ; Ø du trou de patte non mesuré
        return 5.02 + self.trou_diametre / 2

    @property
    def z_objectif(self):  # sans cale
        return self.objectif_carte - self.marge_cale

    @property
    def z_appui_tete(self):  # face du corps côté objectif
        return self.z_objectif + self.anneau_saillie

    @property
    def x_bord_patte(self):  # bord du corps côté patte
        return self.tete_longueur - self.objectif_depuis_bout

    @property
    def x_trou(self):
        return self.x_bord_patte + self.patte_longueur - self.trou_depuis_bout

    @property
    def x_bout_patte(self):
        return self.x_bord_patte + self.patte_longueur

    @property
    def plot_hauteur(self):  # sous la patte, depuis la face d'appui
        return self.tete_epaisseur - self.patte_epaisseur

    @property
    def z_champ(self):  # objectif le plus haut
        return self.z_objectif + self.cale_max

    @property
    def champ_sol(self):
        return tuple(c * self.z_champ / self.champ_ref_distance + 2 * self.marge_champ for c in self.champ_ref)

    @property
    def champ_xy(self):
        return (self.champ_sol[1], self.champ_sol[0]) if self.capteur_rotation == 90 else self.champ_sol

    @property
    def x_montant(self):  # face avant du montant et début du plot
        return self.x_bord_patte + self.fenetre_patte + self.jeu_fenetre

    @property
    def x_dos(self):  # face arrière du montant
        return self.x_bout_patte + self.bord_epaisseur

    @property
    def x_semelle(self):  # avant de la semelle, devant les nervures
        return self.x_montant - self.nervure[0] - 3

    @property
    def z_semelle(self):  # dessous de la semelle = fond de l'empreinte
        return -self.empreinte_profondeur

    @property
    def z_ecrou_pied(self):
        return self.z_semelle + self.ecrou_pied_hauteur

    @property
    def z_tete_vis_pied(self):  # appui des têtes de vis, au fond des lamages
        return -self.socle_epaisseur + self.pied_lamage[1]

    @property
    def pied_vis(self):
        return tuple(
            (x, self.patte_decalage + sy * self.pied_vis_ecart)
            for x in (self.x_montant + self.pied_vis_recul[0], self.x_dos - self.pied_vis_recul[1])
            for sy in (-1, 1)
        )

    @property
    def z_plot(self):
        return self.z_appui_tete + self.plot_hauteur

    @property
    def z_ecrou_patte(self):
        return self.z_plot - self.ecrou_profondeur - self.ecrou_epaisseur - self.jeu_ecrou

    @property
    def z_ecrou_jonction(self):
        return (
            self.z_appui_tete
            - self.plateau_epaisseur
            - self.jonction_ecrou_profondeur
            - self.ecrou_epaisseur
            - self.jeu_ecrou
        )

    @property
    def reperes_profondeur(self):
        # creux aussi profonds que les objets : les repères affleurent, l'image est jugée à z = 0
        return self.reperes_hauteur if self.reperes_profondeur_choisie is None else self.reperes_profondeur_choisie

    @property
    def image_reelle(self):
        # image réelle à la hauteur nominale (reperes_cadrage), sans marge
        sol = tuple(c * self.reperes_cadrage / self.champ_ref_distance for c in self.champ_ref)
        return (sol[1], sol[0]) if self.capteur_rotation == 90 else sol

    @property
    def reperes_y(self):  # milieu de la bande du bas
        return (self.logement[0][1] - self.image_reelle[1] / 2) / 2


PARAMS = ParamsPotence()
