"""Affichage et saisies dans le terminal.

C'est le seul module du jeu qui utilise print() et input().
"""

from petlife import config
from petlife.actions.actions import Action, ActionResult
from petlife.creature.creature import Creature, NameCheck, check_name
from petlife.creature.species import Species

BAR_LENGTH = 20

ACTION_MESSAGES = {
    Action.FEED: "Vous nourrissez {name}.",
    Action.PLAY: "Vous jouez avec {name}.",
    Action.SLEEP: "{name} fait une sieste.",
    Action.HEAL: "Vous soignez {name}.",
}

REFUSAL_MESSAGES = {
    ActionResult.NOT_HUNGRY: "{name} n'a pas faim.",
    ActionResult.TOO_TIRED: "{name} est trop fatigué pour jouer.",
    ActionResult.NOT_SLEEPY: "{name} n'a pas sommeil.",
    ActionResult.ALREADY_HEALTHY: "{name} est en pleine forme.",
}

NAME_ERROR_MESSAGES = {
    NameCheck.TOO_LONG: f"Le nom doit faire {config.NAME_MAX_LENGTH} caractères maximum.",
    NameCheck.INVALID_CHARACTER: "Le nom contient un caractère non autorisé.",
}


def ask_number(prompt: str, valid_numbers: list[int]) -> int:
    """Demande un nombre jusqu'à ce que le joueur saisisse un choix valide."""
    while True:
        answer = input(prompt).strip()
        if answer.isdigit() and int(answer) in valid_numbers:
            return int(answer)
        print("Choix invalide.")


def show_welcome() -> None:
    """Affiche le message d'accueil du jeu."""
    print()
    print("=== Bienvenue dans PetLife ! ===")
    print()


def ask_species(all_species: tuple[Species, ...]) -> Species:
    """Affiche les espèces disponibles et renvoie celle choisie par le joueur."""
    print("Choisissez votre créature :")
    for number, species in enumerate(all_species, start=1):
        print(f"{number}. {species.name} ({species.animal}) : {species.description}")
    valid_numbers = list(range(1, len(all_species) + 1))
    choice = ask_number("Votre choix : ", valid_numbers)
    return all_species[choice - 1]


def show_hatching(species: Species) -> None:
    """Annonce la réception et l'éclosion de l'œuf de l'espèce choisie."""
    print()
    print(f"Vous recevez un œuf de {species.name}... Il éclot !")
    print()


def ask_name(species: Species) -> str:
    """Demande un nom valide pour la créature (Entrée = nom de l'espèce)."""
    prompt = f"Nom de votre créature (Entrée pour garder « {species.name} ») : "
    while True:
        result, name = check_name(input(prompt), species)
        if result is NameCheck.OK:
            return name
        print(NAME_ERROR_MESSAGES[result])


def format_bar(value: int) -> str:
    """Construit une barre de progression textuelle pour une valeur sur 100."""
    filled = round(value * BAR_LENGTH / 100)
    return "[" + "#" * filled + "." * (BAR_LENGTH - filled) + "]"


def show_status(creature: Creature) -> None:
    """Affiche le nom, l'espèce, l'âge et les quatre caractéristiques."""
    species = creature.species
    print()
    print(f"=== {creature.name} ({species.animal}) - Âge : {creature.age} ===")
    print(f"Faim     : {creature.hunger:>3}/100 {format_bar(creature.hunger)}")
    print(f"Énergie  : {creature.energy:>3}/100 {format_bar(creature.energy)}")
    print(f"Bonheur  : {creature.happiness:>3}/100 {format_bar(creature.happiness)}")
    print(f"Santé    : {creature.health:>3}/100 {format_bar(creature.health)}")
    print()


def ask_menu_choice(menu_options: tuple[tuple[int, str], ...]) -> int:
    """Affiche le menu principal et renvoie le numéro choisi par le joueur."""
    for number, label in menu_options:
        print(f"{number}. {label}")
    valid_numbers = [number for number, _ in menu_options]
    return ask_number("Votre choix : ", valid_numbers)


def show_action_done(creature: Creature, action: Action) -> None:
    """Affiche le message correspondant à l'action réalisée."""
    print()
    print(ACTION_MESSAGES[action].format(name=creature.name))


def show_refusal(creature: Creature, result: ActionResult) -> None:
    """Affiche pourquoi l'action a été refusée."""
    print()
    print(REFUSAL_MESSAGES[result].format(name=creature.name))
    print()


def show_death(creature: Creature) -> None:
    """Annonce la mort de la créature et la fin de la partie."""
    print(f"{creature.name} est mort... Partie terminée.")


def show_goodbye() -> None:
    """Affiche le message de fin quand le joueur quitte."""
    print()
    print("À bientôt !")


def show_interrupted() -> None:
    """Affiche un message quand la partie est interrompue (Ctrl+C ou Ctrl+D)."""
    print()
    print("Partie interrompue. À bientôt !")
