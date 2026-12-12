"""Déroulement d'une partie : création de la créature puis boucle des tours."""

from petlife.actions.actions import feed, heal, play, sleep
from petlife.core.turn import advance_turn
from petlife.creature.creature import create_creature, is_alive
from petlife.creature.species import ALL_SPECIES
from petlife.ui import terminal


def run_game():
    """Lance une partie complète, de la création de la créature à la fin."""
    terminal.show_welcome()
    species = terminal.ask_species(ALL_SPECIES)
    terminal.show_hatching(species)
    name = terminal.ask_name(species)
    creature = create_creature(species, name)
    terminal.show_status(creature)

    while True:
        choice = terminal.ask_menu_choice()

        if choice == 0:
            terminal.show_goodbye()
            return
        if choice == 5:
            terminal.show_status(creature)
            continue

        if choice == 1:
            result = feed(creature)
        elif choice == 2:
            result = play(creature)
        elif choice == 3:
            result = sleep(creature)
        else:
            result = heal(creature)

        if result != "ok":
            terminal.show_refusal(creature, result)
            continue

        terminal.show_action_done(creature, choice)
        advance_turn(creature)
        terminal.show_status(creature)

        if not is_alive(creature):
            terminal.show_death(creature)
            return
