# Relevés pour le support de l'écran

Valeurs utilisées dans `support_ecran/parametres.py`. Repère du Gerber : centre du bout
arrondi de la carte à l'origine, +Y vers le bout arrondi, vu de dessus ; z = 0 sur le dessus
du circuit.

| Valeur | Mesure | Source | Date |
|---|---|---|---|
| Forme de la pièce | toutes les cotes du support ; le modèle build123d suit la pièce d'origine à 2 µm près | [document Onshape](https://cad.onshape.com/documents/2855c5f3f0a0219f95048c0e/w/937b70e7e6b0ecd45c314077/e/42ac6994fd0fc251645e6fa1) de Sébastien Nedjar, export STEP « Screen_Holder_V1c - Holder » | 2026-12-24 |
| Trous du circuit | quatre trous Ø 3 en (±14,01 ; 9,45) et (±8,7 ; −23,3) : ceux du support tombent en face | `V1c-IndC/STEP` de steami-reference-design | 2026-12-24 |
