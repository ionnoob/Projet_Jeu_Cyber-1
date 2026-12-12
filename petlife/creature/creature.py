"""La créature du joueur, ses caractéristiques et les règles de son nom.

Une créature est un dictionnaire qui contient son nom, son espèce,
ses quatre caractéristiques et son âge.
"""

from petlife import config
from petlife.utils.helpers import clamp


def create_creature(species, name):
    """Crée une nouvelle créature de l'espèce donnée avec les valeurs de départ."""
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
    """Ramène les quatre caractéristiques de la créature entre 0 et 100."""
    for stat in ["hunger", "energy", "happiness", "health"]:
        creature[stat] = clamp(creature[stat], config.STAT_MIN, config.STAT_MAX)


def is_alive(creature):
    """Renvoie True si la créature est encore en vie (santé supérieure à 0)."""
    return creature["health"] > config.STAT_MIN


def check_name(raw_name, species):
    """Vérifie le nom saisi et renvoie (résultat, nom retenu).

    Le résultat vaut "ok", "too_long" ou "invalid_character".
    Un nom vide est remplacé par le nom de l'espèce, comme dans Pokémon.
    """
    name = raw_name.strip()
    if name == "":
        return "ok", species["name"]
    if len(name) > config.NAME_MAX_LENGTH:
        return "too_long", name
    for character in name:
        if not character.isalnum() and character not in config.NAME_ALLOWED_SYMBOLS:
            return "invalid_character", name
    return "ok", name
