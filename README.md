# PetLife

Jeu de simulation d'élevage de créatures virtuelles, inspiré des Tamagotchis, réalisé dans le cadre du **Projet S1** du Bachelor Cybersécurité d'EPITA (2026-2027).

Le joueur adopte une créature issue d'un œuf, lui donne un nom et s'en occupe tout au long de sa vie : il la nourrit, joue avec elle, la fait dormir et la soigne. Ses choix influencent l'état de la créature, son développement et la forme qu'elle prendra à l'âge adulte. L'objectif est de découvrir les six formes adultes afin de compléter sa collection.

## Équipe

| Membre | Rôle |
| --- | --- |
| _à compléter_ | Logique du jeu (créature, espèces, actions, tours) |
| _à compléter_ | Boucle de jeu et affichage terminal |
| _à compléter_ | Spécifications fonctionnelles et documentation |
| _à compléter_ | Fonctionnalités futures et tests |

## Prérequis

- Python 3.10 ou supérieur
- Aucune bibliothèque externe

## Lancement

Depuis la racine du projet :

```sh
./application.sh
```

Le script lance le programme principal (`main.py`). Il ne prend aucun paramètre et utilise uniquement des chemins relatifs.

## Arborescence

```
Projet_Jeu_Cyber-1/
├── README.md
├── application.sh          # script de lancement
├── main.py                 # point d'entrée du programme
├── docs/
│   └── rules.md            # règles du jeu et valeurs numériques
└── petlife/
    ├── config.py           # toutes les constantes du jeu
    ├── core/
    │   ├── game.py         # état de la partie et boucle principale
    │   └── turn.py         # passage d'un tour (évolution des besoins)
    ├── creature/
    │   ├── creature.py     # la créature et ses caractéristiques
    │   └── species.py      # les trois espèces et leurs particularités
    ├── actions/
    │   └── actions.py      # nourrir, jouer, dormir, soigner
    ├── ui/
    │   └── terminal.py     # affichage et saisies dans le terminal
    └── utils/
        ├── helpers.py      # fonctions utilitaires
        └── rng.py          # génération aléatoire
```

Seule la partie `ui/` affiche du texte ou lit les saisies du joueur ; le reste du code contient uniquement la logique du jeu.

## Avancement

### Jalon J1

- [ ] Création d'une créature parmi les trois espèces, choix de son nom
- [ ] Affichage des quatre caractéristiques : faim, énergie, bonheur, santé
- [ ] Actions principales : nourrir, jouer, dormir, soigner
- [ ] Système de tours et évolution automatique des besoins
- [ ] Gestion des choix invalides et des actions impossibles
- [ ] Spécifications fonctionnelles (T1)

### Jalons suivants

- [ ] Évolution des créatures (bébé, adolescent, adulte) et six formes adultes
- [ ] Événements aléatoires
- [ ] Deux mini-jeux et boutique
- [ ] Collection
- [ ] Sauvegarde et chargement
- [ ] Deux fonctionnalités additionnelles (à faire valider)
