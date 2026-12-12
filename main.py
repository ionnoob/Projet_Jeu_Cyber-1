"""Point d'entrée du jeu PetLife."""

from petlife.core.game import run_game
from petlife.ui import terminal


def main() -> None:
    """Lance le jeu et termine proprement en cas d'interruption (Ctrl+C ou Ctrl+D)."""
    try:
        run_game()
    except (KeyboardInterrupt, EOFError):
        terminal.show_interrupted()


if __name__ == "__main__":
    main()
