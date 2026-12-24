"""Grille percée au pas EC30, picots et potelets amovibles : ce qui fixe les modules Jacdac sur une table.

Les trous de fixation des modules portent les signaux et l'alimentation du bus : tout y est en plastique.
"""

from build123d import Align, Cone, Location, Pos
from OCP.gp import gp_Trsf

from commun.formes import boite, cylindre

# Entraxe des trous en pas de grille (largeur, hauteur) : catalogue github.com/jacdac/jacdac, devices/kittenbot
MODULES = {
    "curseur": (5, 2),
    "bouton rotatif": (3, 2),
    "bouton carré": (3, 2),
    "lumière": (2, 2),
    "aimant": (2, 2),
    "anneau": (3, 3),
}


def trou(p, colonne, rangee):
    """Centre (x, y) d'un trou de la grille, depuis le coin (-X, -Y)."""
    return (p.grille_origine[0] + colonne * p.grille_pas, p.grille_origine[1] + rangee * p.grille_pas)


def tronc(z, r0, r1, h):
    return Pos(0, 0, z) * Cone(r0, r1, h, align=(Align.CENTER, Align.CENTER, Align.MIN))


def tige(p):
    """Tige d'un picot ou d'un potelet, bout chanfreiné en z = 0 : au repos, plus grosse que le trou de la table."""
    r = p.picot_tige[0] / 2 + p.jeu_tige + p.serrage_tige
    h, k = p.picot_tige[1], p.chanfrein_tige
    return tronc(0, r - k, r, k) + cylindre(0, 0, k, r, h - k)


def fendre(p, piece):
    """Fente dans le plan XZ, de la tige jusqu'au-dessus : les deux moitiés se resserrent à l'enfoncement."""
    largeur, entame = p.picot_fente
    return piece - boite(-10, -largeur / 2, -1, 20, largeur, p.picot_tige[1] + entame + 1)


def coucher(p, debout):
    """Pièce debout couchée sur un méplat côté -X, axe selon +X, pour l'imprimer sans support."""
    m = p.picot_meplat
    quart = gp_Trsf()  # (x, y, z) -> (-z, y, x + m) : matrice exacte, sans cosinus à 1e-16 qui varient d'une machine à l'autre
    quart.SetValues(0, 0, -1, 0, 0, 1, 0, 0, 1, 0, 0, m)
    return Location(quart) * (debout - boite(-20, -20, -1, 20 - m, 40, 100))


def picot_debout(p):
    """Picot tige en bas : tige fendue, collerette qui porte le module, téton chanfreiné."""
    (_, ht), (dc, hc), (dn, hn) = p.picot_tige, p.picot_collerette, p.picot_teton
    pointe = 0.5
    return fendre(p, tige(p) + cylindre(0, 0, ht, dc / 2, hc)
                  + cylindre(0, 0, ht + hc, dn / 2, hn - pointe) + tronc(ht + hc + hn - pointe, dn / 2, dn / 2 - pointe, pointe))


def picot_a_plat(p):
    return coucher(p, picot_debout(p))


def picot(p, colonne, rangee):
    """Picot enfoncé dans un trou de la grille (tige au repos, non refermée)."""
    return Pos(*trou(p, colonne, rangee), -p.picot_tige[1]) * picot_debout(p)


def potelet_debout(p):
    """Potelet tige en bas : on y enroule les câbles, que la tête retient."""
    (_, ht), (dc, _), (d, h, tete) = p.picot_tige, p.picot_collerette, p.potelet
    evase = (tete - d) / 2
    return fendre(p, tige(p) + tronc(ht, dc / 2, d / 2, (d - dc) / 2)
                  + cylindre(0, 0, ht + (d - dc) / 2, d / 2, h - (d - dc) / 2 - evase - 1)
                  + tronc(ht + h - evase - 1, d / 2, tete / 2, evase) + cylindre(0, 0, ht + h - 1, tete / 2, 1))


def potelet_a_plat(p):
    return coucher(p, potelet_debout(p))


def module(p, entraxe, colonne, rangee, cables=False):
    """Circuit d'un module EC30 posé sur ses picots (contrôle), câbles branchés à gauche et à droite en option."""
    x, y = trou(p, colonne, rangee)
    w, h = (n * p.grille_pas for n in entraxe)
    bord, depassement = p.module_bord
    z, ep = p.picot_collerette[1], p.pcb_epaisseur
    x0, x1 = x - bord - depassement, x + w + bord + depassement
    volume = boite(x0, y - bord, z, x1 - x0, h + 2 * bord, ep)
    volume -= [cylindre(x + i * w, y + k * h, z - 1, 3.1 / 2, ep + 2) for i in (0, 1) for k in (0, 1)]
    if cables:
        longueur, largeur, epaisseur = p.jacdac
        for debut in (x0 + p.jacdac_recouvrement - longueur, x1 - p.jacdac_recouvrement):
            volume += boite(debut, y + h / 2 - largeur / 2, z - epaisseur, longueur, largeur, ep + 2 * epaisseur)
    return volume
