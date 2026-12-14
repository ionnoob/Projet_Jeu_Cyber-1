"""Passage d'un tour : les besoins de la creature evolue tout seul."""

from petlife import config
from petlife.creature.creature import keep_stats_in_bounds


def compute_health_change(creature):
    """Calcule de cb la santé change ce tour, depend de l'etat de la creature."""
    change = 0
    if creature["hunger"] >= config.STARVING_MIN_HUNGER:  # affamé
        change += config.STARVING_HEALTH
    if creature["energy"] <= config.EXHAUSTED_MAX_ENERGY:  # trop fatigué
        change += config.EXHAUSTED_HEALTH
    if creature["happiness"] <= config.SAD_MAX_HAPPINESS:  # triste
        change += config.SAD_HEALTH
    # everything ok -> +2
    if (creature["hunger"] <= config.WELL_MAX_HUNGER
            and creature["energy"] >= config.WELL_MIN_ENERGY
            and creature["happiness"] >= config.WELL_MIN_HAPPINESS):
        change += config.WELL_HEALTH
    return change


def advance_turn(creature):
    """Fait passer 1 tour : besoins selon l'espece, puis santé, puis age +1."""
    # 1) needs depending on the species
    species = creature["species"]
    creature["hunger"] += species["hunger_per_turn"]
    creature["energy"] += species["energy_per_turn"]
    creature["happiness"] += species["happiness_per_turn"]
    keep_stats_in_bounds(creature)

    # 2) la santé
    creature["health"] += compute_health_change(creature)
    keep_stats_in_bounds(creature)

    # 3) age
    creature["age"] += 1
