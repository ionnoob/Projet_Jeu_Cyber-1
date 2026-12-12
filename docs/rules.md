# Règles du jeu et valeurs numériques

Ce document fixe toutes les règles et valeurs numériques de PetLife pour le jalon J1. Les valeurs du code (`petlife/config.py`) doivent rester identiques à celles-ci.

## Espèces

Le joueur choisit l'espèce de sa créature parmi les trois suivantes.

| Espèce | Animal | Particularité |
|---|---|---|
| **Fenrir** | Loup | A besoin de **jouer souvent** : son bonheur baisse deux fois plus vite |
| **Rakan** | Renard | A besoin de **plus d'attention** : sa faim, son énergie et son bonheur baissent tous plus vite |
| **Nyx** | Chat | A besoin de **se reposer souvent** : son énergie baisse deux fois plus vite |

## Caractéristiques

Les quatre caractéristiques restent toujours comprises entre 0 et 100 : toute valeur qui dépasse est ramenée à la limite. Pour la faim, **0 signifie rassasié et 100 affamé**.

| Caractéristique | Valeur de départ (toutes espèces) |
|---|---|
| Faim | 30 |
| Énergie | 70 |
| Bonheur | 60 |
| Santé | 80 |
| Âge | 0 tour |

## Actions

| Action | Effet | Refusée si… | Message de refus |
|---|---|---|---|
| **Nourrir** | Faim −30, santé +5 | faim < 20 | « [Nom] n'a pas faim. » |
| **Jouer** | Bonheur +20, énergie −20, faim +10 | énergie < 20 | « [Nom] est trop fatigué pour jouer. » |
| **Dormir** | Énergie +40, faim +10 | énergie > 80 | « [Nom] n'a pas sommeil. » |
| **Soigner** | Santé +25, bonheur −5 | santé ≥ 90 | « [Nom] est en pleine forme. » |
| **Voir l'état** | Aucun effet, le temps n'avance pas | jamais | |

Une action refusée ne fait pas avancer le temps.

## Évolution des besoins à chaque tour

| | Fenrir | Rakan | Nyx |
|---|---|---|---|
| Faim | +5 | +7 | +5 |
| Énergie | −4 | −5 | −8 |
| Bonheur | −6 | −4 | −3 |

La santé change ensuite selon l'état de la créature (les effets s'additionnent) :

- −5 si faim ≥ 80
- −5 si énergie ≤ 10
- −3 si bonheur ≤ 15
- +2 si tout va bien : faim ≤ 50, énergie ≥ 30 et bonheur ≥ 40

## Déroulement d'un tour

1. Le joueur choisit une action dans le menu.
2. Si l'action est refusée, le message de refus s'affiche et le menu revient, sans changer de tour.
3. Sinon, l'effet de l'action s'applique.
4. Les besoins évoluent selon l'espèce, puis la santé change selon l'état.
5. Les valeurs sont ramenées entre 0 et 100.
6. L'âge augmente de 1.
7. Si la santé tombe à 0, la créature meurt : un message s'affiche et la partie se termine.

## Menu

```
1. Nourrir
2. Jouer
3. Dormir
4. Soigner
5. Voir l'état
0. Quitter
```

Une saisie invalide (lettre, saisie vide, nombre hors de la liste) affiche « Choix invalide. » et le jeu redemande, sans changer de tour.

## Création de la créature

1. Le jeu affiche les trois espèces numérotées de 1 à 3, avec leur particularité, et le joueur en choisit une. En cas de saisie invalide, le jeu redemande.
2. Le jeu affiche « Vous recevez un œuf de [espèce]... Il éclot ! »
3. Le jeu demande le nom de la créature, avec les mêmes règles qu'un surnom Pokémon :
   - 12 caractères maximum
   - Entrée sans rien taper : la créature garde le nom de son espèce (ex. « Fenrir »)
   - Caractères autorisés : lettres (accents compris), chiffres, espaces, `-`, `'` et `.`
   - Les espaces en début et en fin de nom sont supprimés
   - Nom trop long : « Le nom doit faire 12 caractères maximum. », puis le jeu redemande
   - Caractère interdit : « Le nom contient un caractère non autorisé. », puis le jeu redemande

## Écran d'état

```
=== Nyx (Chat) - Âge : 4 ===
Faim     :  30/100 [######..............]
Énergie  :  70/100 [##############......]
Bonheur  :  60/100 [############........]
Santé    :  80/100 [################....]
```

## Fin de partie

- Le joueur choisit « Quitter » : le jeu affiche « À bientôt ! » et se ferme.
- La santé tombe à 0 : le jeu affiche « [Nom] est mort... Partie terminée. » et se ferme.
- Ctrl+C ou Ctrl+D : le jeu affiche « Partie interrompue. À bientôt ! » et se ferme sans erreur.
