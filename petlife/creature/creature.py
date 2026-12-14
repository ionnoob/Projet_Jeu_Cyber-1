"""Creature du joueur + ses stats + les regles pour le nom.

La creature c'est juste un dico avec : nom, espece, les 4 stats et l'age.
"""

from petlife import config
from petlife.utils.helpers import clamp


def create_creature(species, name):
    """Cree une nouvelle creature avec les valeurs de depart (cf config.py)."""
    creature = {
        "name": name,
        "species": species,
        "hunger": config.START_HUNGER,
        "energy": config.START_ENERGY,
        "happiness": config.START_HAPPINESS,
        "health": config.START_HEALTH,
        "age": config.START_AGE,
    }
    return creature


def keep_stats_in_bounds(creature):
    """Keeps the 4 stats between 0 and 100."""
    for stat in ["hunger", "energy", "happiness", "health"]:
        creature[stat] = clamp(creature[stat], config.STAT_MIN, config.STAT_MAX)


def is_alive(creature):
    """Renvoi True si la creature est encore vivante (santé > 0)."""
    return creature["health"] > config.STAT_MIN


def check_name(raw_name, species):
    """Verifie le nom tapé par le joueur, renvoie (resultat, nom).
    resultat = "ok", "too_long" ou "invalid_character".
    Nom vide -> on garde le nom de l'espece (comme ds pokemon)."""
    # on enleve les espaces au debut et a la fin
    name = raw_name.strip()
    if name == "":
        return "ok", species["name"]
    if len(name) > config.NAME_MAX_LENGTH:
        return "too_long", name
    # lettres, chiffres + qq symboles seulement
    for character in name:
        if not character.isalnum() and character not in config.NAME_ALLOWED_SYMBOLS:
            return "invalid_character", name
    return "ok", name
