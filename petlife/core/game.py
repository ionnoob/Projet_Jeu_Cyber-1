"""Déroulement d'une partie : création de la créature puis boucle des tours."""

from petlife.actions.actions import Action, ActionResult, perform_action
from petlife.core.turn import advance_turn
from petlife.creature.creature import create_creature
from petlife.creature.species import ALL_SPECIES
from petlife.ui import terminal

MENU_OPTIONS = (
    (1, "Nourrir"),
    (2, "Jouer"),
    (3, "Dormir"),
    (4, "Soigner"),
    (5, "Voir l'état"),
    (0, "Quitter"),
)

ACTIONS_BY_CHOICE = {
    1: Action.FEED,
    2: Action.PLAY,
    3: Action.SLEEP,
    4: Action.HEAL,
}

STATUS_CHOICE = 5
QUIT_CHOICE = 0


def run_game() -> None:
    """Lance une partie complète, de la création de la créature à la fin."""
    terminal.show_welcome()
    species = terminal.ask_species(ALL_SPECIES)
    terminal.show_hatching(species)
    name = terminal.ask_name(species)
    creature = create_creature(species, name)
    terminal.show_status(creature)

    while True:
        choice = terminal.ask_menu_choice(MENU_OPTIONS)

        if choice == QUIT_CHOICE:
            terminal.show_goodbye()
            return
        if choice == STATUS_CHOICE:
            terminal.show_status(creature)
            continue

        action = ACTIONS_BY_CHOICE[choice]
        result = perform_action(action, creature)
        if result is not ActionResult.OK:
            terminal.show_refusal(creature, result)
            continue

        terminal.show_action_done(creature, action)
        advance_turn(creature)
        terminal.show_status(creature)

        if not creature.is_alive():
            terminal.show_death(creature)
            return
