"""Exporte les livrables des objets : pièces à imprimer (stl/*.stl), STEP (step/*.step) et plans cotés
(plans/*.svg et *.cotes.json), dans le dossier de chaque objet.

Usage, depuis la racine du dépôt : python -m commun.exporter [objet ...] [--stl] [--step] [--plans]
Sans objet : tous. Sans option : tout.
"""

import argparse
import json
import re

from build123d import export_step, export_stl

from commun.objets import OBJETS, livrables


def fond_blanc(svg):
    """Ajoute un fond blanc sur la boîte du viewBox : le plan reste lisible sur le thème sombre de GitHub."""
    nombre = r"([-+\d.eE]+)"
    vue = re.search(rf'viewBox="\s*{nombre}\s+{nombre}\s+{nombre}\s+{nombre}\s*"', svg)
    if vue is None:
        raise ValueError("SVG sans viewBox lisible : impossible d'ajouter le fond blanc")
    x, y, largeur, hauteur = vue.groups()
    debut = svg.index(">", vue.end()) + 1
    return svg[:debut] + f'\n<rect x="{x}" y="{y}" width="{largeur}" height="{hauteur}" fill="white"/>' + svg[debut:]


def exporter_plans(objet, dossier=None):
    module = livrables(objet)
    dossier = dossier or OBJETS[objet] / "plans"
    dossier.mkdir(parents=True, exist_ok=True)
    for nom, fabriquer in module.PLANS.items():
        plan = fabriquer(module.PARAMS)
        chemin, releve = dossier / f"{nom}.svg", dossier / f"{nom}.cotes.json"
        texte = json.dumps(plan.releve(), indent=2, ensure_ascii=False) + "\n"
        if chemin.exists() and releve.exists() and releve.read_text() == texte:
            continue  # plan inchangé : l'ordre des chemins SVG varie d'un export à l'autre, on ne réécrit pas
        plan.ecrire(chemin)
        chemin.write_text(fond_blanc(chemin.read_text()))
        releve.write_text(texte)
        print(chemin)


def exporter_step(objet, dossier=None):
    module = livrables(objet)
    dossier = dossier or OBJETS[objet] / "step"
    dossier.mkdir(parents=True, exist_ok=True)
    for nom, fabriquer in module.PIECES.items():
        chemin = dossier / f"{nom}.step"
        export_step(fabriquer(module.PARAMS), str(chemin))
        # horodatage fixe dans l'en-tête : un export sans changement de forme laisse le fichier identique
        texte = re.sub(r"(FILE_NAME\('[^']*',)'[^']*'", r"\1'2000-01-01T00:00:00'", chemin.read_text(), count=1)
        chemin.write_text(texte)
        print(chemin)


def exporter_stl(objet, dossier=None):
    module = livrables(objet)
    dossier = dossier or OBJETS[objet] / "stl"
    dossier.mkdir(parents=True, exist_ok=True)
    for nom, fabriquer in module.PIECES.items():
        chemin = dossier / f"{nom}.stl"
        if not export_stl(fabriquer(module.PARAMS), str(chemin)):
            raise RuntimeError(f"échec de l'export de {chemin}")
        print(chemin)


def main():
    arguments = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    arguments.add_argument("objets", nargs="*", metavar="objet", help=f"parmi : {', '.join(OBJETS)}")
    arguments.add_argument("--plans", action="store_true", help="plans cotés seulement")
    arguments.add_argument("--step", action="store_true", help="STEP seulement")
    arguments.add_argument("--stl", action="store_true", help="STL seulement")
    choix = arguments.parse_args()
    inconnus = set(choix.objets) - set(OBJETS)
    if inconnus:
        arguments.error(f"objet inconnu : {', '.join(sorted(inconnus))} (parmi : {', '.join(OBJETS)})")
    tout = not (choix.plans or choix.step or choix.stl)
    for objet in choix.objets or OBJETS:
        if choix.stl or tout:
            exporter_stl(objet)
        if choix.plans or tout:
            exporter_plans(objet)
        if choix.step or tout:
            exporter_step(objet)


if __name__ == "__main__":
    main()
