"""Affichage et saisies dans le terminal.

C'est le seul module du jeu qui utilise print() et input().
"""

from petlife import config
from petlife.creature.creature import check_name

BAR_LENGTH = 20

ACTION_MESSAGES = {
    1: "Vous nourrissez {name}.",
    2: "Vous jouez avec {name}.",
    3: "{name} fait une sieste.",
    4: "Vous soignez {name}.",
}

REFUSAL_MESSAGES = {
    "not_hungry": "{name} n'a pas faim.",
    "too_tired": "{name} est trop fatigué pour jouer.",
    "not_sleepy": "{name} n'a pas sommeil.",
    "already_healthy": "{name} est en pleine forme.",
}

NAME_ERROR_MESSAGES = {
    "too_long": "Le nom doit faire " + str(config.NAME_MAX_LENGTH) + " caractères maximum.",
    "invalid_character": "Le nom contient un caractère non autorisé.",
}


def ask_number(prompt, valid_numbers):
    """Demande un nombre jusqu'à ce que le joueur saisisse un choix valide."""
    while True:
        answer = input(prompt).strip()
        if answer.isdigit() and int(answer) in valid_numbers:
            return int(answer)
        print("Choix invalide.")


def show_welcome():
    """Affiche le message d'accueil du jeu."""
    print()
    print("=== Bienvenue dans PetLife ! ===")
    print()


def ask_species(all_species):
    """Affiche les espèces disponibles et renvoie celle choisie par le joueur."""
    print("Choisissez votre créature :")
    for i in range(len(all_species)):
        species = all_species[i]
        print(f"{i + 1}. {species['name']} ({species['animal']}) : {species['description']}")
    choice = ask_number("Votre choix : ", [1, 2, 3])
    return all_species[choice - 1]


def show_hatching(species):
    """Annonce la réception et l'éclosion de l'œuf de l'espèce choisie."""
    print()
    print(f"Vous recevez un œuf de {species['name']}... Il éclot !")
    print()


def ask_name(species):
    """Demande un nom valide pour la créature (Entrée = nom de l'espèce)."""
    prompt = f"Nom de votre créature (Entrée pour garder « {species['name']} ») : "
    while True:
        result, name = check_name(input(prompt), species)
        if result == "ok":
            return name
        print(NAME_ERROR_MESSAGES[result])


def make_bar(value):
    """Construit une barre de 20 caractères qui représente une valeur sur 100."""
    filled = round(value * BAR_LENGTH / 100)
    return "[" + "#" * filled + "." * (BAR_LENGTH - filled) + "]"


def show_status(creature):
    """Affiche le nom, l'espèce, l'âge et les quatre caractéristiques."""
    print()
    print(f"=== {creature['name']} ({creature['species']['animal']}) - Âge : {creature['age']} ===")
    print(f"Faim     : {make_bar(creature['hunger'])} {creature['hunger']}/100")
    print(f"Énergie  : {make_bar(creature['energy'])} {creature['energy']}/100")
    print(f"Bonheur  : {make_bar(creature['happiness'])} {creature['happiness']}/100")
    print(f"Santé    : {make_bar(creature['health'])} {creature['health']}/100")
    print()


def ask_menu_choice():
    """Affiche le menu principal et renvoie le numéro choisi par le joueur."""
    print("1. Nourrir")
    print("2. Jouer")
    print("3. Dormir")
    print("4. Soigner")
    print("5. Voir l'état")
    print("0. Quitter")
    return ask_number("Votre choix : ", [0, 1, 2, 3, 4, 5])


def show_action_done(creature, choice):
    """Affiche le message correspondant à l'action réalisée."""
    print()
    print(ACTION_MESSAGES[choice].format(name=creature["name"]))


def show_refusal(creature, result):
    """Affiche pourquoi l'action a été refusée."""
    print()
    print(REFUSAL_MESSAGES[result].format(name=creature["name"]))
    print()


def show_death(creature):
    """Annonce la mort de la créature et la fin de la partie."""
    print(f"{creature['name']} est mort... Partie terminée.")


def show_goodbye():
    """Affiche le message de fin quand le joueur quitte."""
    print()
    print("À bientôt !")


def show_interrupted():
    """Affiche un message quand la partie est interrompue (Ctrl+C ou Ctrl+D)."""
    print()
    print("Partie interrompue. À bientôt !")
