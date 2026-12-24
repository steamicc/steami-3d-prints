# Relevés de la carte et de ses câbles

Valeurs utilisées dans `parametres.py`. Repère du Gerber : centre du bout arrondi de la
carte à l'origine, +Y vers le bout arrondi, vu de dessus.

| Valeur | Mesure | Source | Date |
|---|---|---|---|
| Fiche USB-C | à ~16° de l'axe +Y du Gerber, vers −X du Gerber (`usb_angle = 16`) ; passage de 14 mm (`usb_largeur`) | capture règle + carte | 2026-11-27 |
| Fil de batterie | sort sous la carte, côté connecteur micro:bit ; longueur 13 cm | captures et utilisateur | 2026-11-27 |
| Batterie LiPo | ~40 × 20 × 10 mm (`batterie = [40, 20, 10]`) | utilisateur | 2026-11-27 |
| Épaisseur de la carte (V1c) | 10 mm au total : support d'écran 6 mm dessus, circuit 1,6 mm, buzzer 3 mm dessous (composant le plus épais) | utilisateur | 2026-11-27 |
| Dessous de la V1b | deux connecteurs Grove au bord, de part et d'autre de la partie ronde (Gerber : 14 < \|x\| < 34, −21 < y < −3) ; prise USB-C sous le circuit | photo du dessous | 2026-11-27 |
| Hauteurs de la V1c | de −5,33 mm (connecteur de batterie J1, dessous) à +5 mm (D-PAD, dessus), depuis le dessus du circuit ; l'écran, absent du modèle, reste à 6 mm | `V1c-IndC/STEP` de steami-reference-design | 2026-12-19 |
| Bout micro:bit de la V1c | aucun composant à moins de 7 mm du bord | `V1c-IndC/Pick and Place` de steami-reference-design | 2026-12-19 |
| Câble Jacdac | câble plat de 4,5 × 1,5 mm ; connecteur de 9,5 × 4,65 mm, 18,5 mm de long avec son manchon ; carte engagée de 5,5 mm au plus ; non vérifié sur nos câbles | github.com/jacdac/jacdac-ddk, `connector/JACDAC-Connector-by-Yuliang-2020-11-28.pdf` | 2026-12-19 |
