# Établi Jacdac

Une grande table percée pour préparer un montage avec une dizaine de modules
[Jacdac](https://jacdac.github.io/jacdac-docs/), avec un tiroir dessous pour ranger les modules,
les picots et les câbles. Elle sera faite de blocs identiques de 160 × 170 mm, chacun avec son
tiroir, qui s'assemblent à deux ou à quatre et s'empilent après usage.

**État au 2026-12-24** : seule l'**éprouvette** existe, un bloc miniature à imprimer pour essayer
le tiroir, l'assemblage et la pile. Elle n'a pas encore été imprimée. Le bloc complet sera publié
après cet essai : [suivi](https://github.com/steamicc/steami-3d-prints/issues/19).

Pour un montage de quelques modules, la [table Jacdac](../table-jacdac/README.md) suffit, et elle
existe déjà.

![L'éprouvette : deux blocs côte à côte avec un tiroir tiré, deux blocs en pile, et la vue de dessous avec la clé](images/eprouvette.svg)

## Imprimer l'éprouvette

| Pièce | Fichier | Nombre | Position |
|---|---|---|---|
| Bloc miniature | `stl/eprouvette-bloc.stl` | **2** | dessus de la table contre le plateau d'impression |
| Tiroir | `stl/eprouvette-tiroir.stl` | 1 | à l'endroit |
| Clé | `stl/eprouvette-cle.stl` | 1 | couchée |
| Cloison longue | `stl/eprouvette-cloison-longue.stl` | 1 | à plat |
| Cloison courte | `stl/eprouvette-cloison-courte.stl` | 1 | à plat |
| Pion du plateau de carte | `stl/pion-carte.stl` | 2 | couché, sur son méplat |
| Picot | [`picot.stl`](../table-jacdac/stl/picot.stl) de la table Jacdac | 2 | couché, sur son méplat |

Les fichiers sont déjà dans la bonne position. **Désactiver les supports** : en automatique, le
slicer en mettrait dans la glissière. Couches de 0,2 mm, 2 parois, en PETG de préférence. Compter
environ 1 h et 22 g par bloc, 30 min et 10 g pour le tiroir (estimations de Bambu Studio pour une
H2C).

## Essayer

**Le tiroir**

- [ ] Il entre en forçant un peu au passage des bosses, puis glisse sans coincer.
- [ ] Fermé, il ne s'ouvre pas quand on penche le bloc vers l'avant ; un petit effort l'ouvre.
- [ ] Un second cran l'arrête avant qu'il sorte.
- [ ] Il ne tombe pas quand on soulève le bloc.
- [ ] Les cloisons se glissent à la main dans leurs rainures et y restent.

Les parois de l'éprouvette sont courtes, donc bien plus raides que celles du vrai tiroir. Ses
bosses sont plus basses pour compenser : cet essai montre que le cran fonctionne, pas l'effort
qu'il demandera sur le bloc complet.

La cloison longue se place dans la rainure **du milieu** ; la courte entre elle et la façade, ou
entre elle et le fond.

**L'assemblage**

- [ ] Glisser la clé par-dessous dans la rainure d'un bloc : elle entre à la main
  et ne tombe pas seule. Un seul de ses deux côtés a les petites arêtes qui serrent : si elle ne
  tient pas, présenter l'autre.
- [ ] Descendre le second bloc sur la clé : les deux tables sont au même niveau, sans jeu gênant.
- [ ] Un module fixé par deux picots, un sur chaque bloc, se pose sans forcer.
- [ ] Recommencer avec les rainures arrière, les deux blocs dos à dos.

**La pile**

- [ ] Un bloc posé sur l'autre ne glisse pas, et le tiroir du dessous s'ouvre.

**La carte** (facultatif : il faut un [plateau de rangement](../rangement-cartes/README.md) déjà imprimé)

- [ ] Enfoncer les deux pions dans les trous aux deux bouts de la rangée avant, à gauche
  dans celui du milieu des trois trous serrés. Le plateau de rangement se pose dessus sans bouger ; il dépasse largement de l'éprouvette, le soutenir de la main.
- [ ] Aucun éclat entre les trois trous serrés.

Noter ce qui ne va pas dans [l'issue](https://github.com/steamicc/steami-3d-prints/issues/19). Les
cotes à vérifier sur un tirage sont sur le plan [`plans/eprouvette.svg`](plans/eprouvette.svg).

## À mesurer pour le bloc complet

- la hauteur du module le plus haut, capuchon compris : le tiroir est prévu pour 25 mm ;
- les dimensions du concentrateur Jacdac.

## Modifier le modèle

Les cotes sont dans `etabli_jacdac/parametres.py` ; l'éprouvette est le même modèle que le bloc
complet, en plus petit. Selon le résultat de l'essai :

| Défaut | Paramètre à changer |
|---|---|
| Le tiroir frotte ou ballotte | `jeu_tiroir`, et `bosse` dans la même proportion |
| La clé n'entre pas, ou tombe | `cle_serrage`, première valeur |
| Les cloisons forcent ou ballottent | `jeu_cloison` |

Installation et tests : [`commun/README.md`](../commun/README.md). Depuis la racine du dépôt :

```bash
~/venvs/build123d/bin/python -m commun.exporter etabli-jacdac
~/venvs/build123d/bin/python etabli-jacdac/outils/illustration.py
```
