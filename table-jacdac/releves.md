# Relevés pour la table Jacdac

Valeurs utilisées dans `ParamsEC30`, de `commun/parametres.py`. Le câble et le connecteur Jacdac sont
dans [`commun/releves.md`](../commun/releves.md).

| Valeur | Mesure | Source | Date |
|---|---|---|---|
| Modules Jacdac (EC30) | trous de 3,1 mm au pas de 10 mm, bord à 2,5 mm des trous, connecteurs dépassant de 1,5 mm ; non vérifié sur les modules | github.com/jacdac/jacdac-docs, `ddk/design/ec30.mdx` ; formats : github.com/jacdac/jacdac, `devices/kittenbot` | 2026-12-19 |
| Jeu des picots | trou 3 de `eprouvette-trous` (0,1 mm par côté) : le picot entre et sort sans forcer ; le trou 2 (0,05 mm) oblige à forcer pour le sortir | essai d'insertion, picot enfoncé par la face posée sur le plateau d'impression | 2026-12-22 |
| Picots pleins dans la table | imprimés debout, ils demandent des supports, cassent facilement et s'enfoncent mal dans la table, au même jeu que le trou 3 ; d'où les picots couchés à tige fendue | essai de la table imprimée, avec des modules KittenBot | 2026-12-24 |
| Picots à tige fendue | imprimés, ils conviennent avec les cotes actuelles (`jeu_tige` 0,1 mm, `serrage_tige` 0,1 mm) ; retour d'usage, sans mesure | essai de l'utilisateur | 2026-12-30 |
