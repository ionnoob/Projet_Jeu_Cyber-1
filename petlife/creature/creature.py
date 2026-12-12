"""La créature du joueur, ses caractéristiques et les règles de son nom."""

from dataclasses import dataclass
from enum import Enum, auto

from petlife import config
from petlife.creature.species import Species
from petlife.utils.helpers import clamp


class NameCheck(Enum):
    """Résultat de la vérification d'un nom saisi par le joueur."""

    OK = auto()
    TOO_LONG = auto()
    INVALID_CHARACTER = auto()


@dataclass
class Creature:
    """Une créature : son nom, son espèce, ses quatre caractéristiques et son âge."""

    name: str
    species: Species
    hunger: int = config.START_HUNGER
    energy: int = config.START_ENERGY
    happiness: int = config.START_HAPPINESS
    health: int = config.START_HEALTH
    age: int = config.START_AGE

    def keep_stats_in_bounds(self) -> None:
        """Ramène les quatre caractéristiques entre 0 et 100."""
        self.hunger = clamp(self.hunger, config.STAT_MIN, config.STAT_MAX)
        self.energy = clamp(self.energy, config.STAT_MIN, config.STAT_MAX)
        self.happiness = clamp(self.happiness, config.STAT_MIN, config.STAT_MAX)
        self.health = clamp(self.health, config.STAT_MIN, config.STAT_MAX)

    def is_alive(self) -> bool:
        """Indique si la créature est encore en vie (santé supérieure à 0)."""
        return self.health > config.STAT_MIN


def check_name(raw_name: str, species: Species) -> tuple[NameCheck, str]:
    """Vérifie le nom saisi et renvoie (résultat, nom retenu).

    Un nom vide est remplacé par le nom de l'espèce, comme dans Pokémon.
    """
    name = raw_name.strip()
    if name == "":
        return NameCheck.OK, species.name
    if len(name) > config.NAME_MAX_LENGTH:
        return NameCheck.TOO_LONG, name
    for character in name:
        if not (character.isalnum() or character in config.NAME_ALLOWED_SYMBOLS):
            return NameCheck.INVALID_CHARACTER, name
    return NameCheck.OK, name


def create_creature(species: Species, name: str) -> Creature:
    """Crée une créature de l'espèce donnée avec les valeurs de départ."""
    return Creature(name=name, species=species)
