"""Passage d'un tour : évolution automatique des besoins de la créature."""

from petlife import config
from petlife.creature.creature import keep_stats_in_bounds


def compute_health_change(creature):
    """Calcule de combien la santé change ce tour, selon l'état de la créature."""
    change = 0
    if creature["hunger"] >= config.STARVING_MIN_HUNGER:
        change += config.STARVING_HEALTH
    if creature["energy"] <= config.EXHAUSTED_MAX_ENERGY:
        change += config.EXHAUSTED_HEALTH
    if creature["happiness"] <= config.SAD_MAX_HAPPINESS:
        change += config.SAD_HEALTH
    if (creature["hunger"] <= config.WELL_MAX_HUNGER
            and creature["energy"] >= config.WELL_MIN_ENERGY
            and creature["happiness"] >= config.WELL_MIN_HAPPINESS):
        change += config.WELL_HEALTH
    return change


def advance_turn(creature):
    """Fait passer un tour : besoins selon l'espèce, puis santé, puis âge + 1."""
    species = creature["species"]
    creature["hunger"] += species["hunger_per_turn"]
    creature["energy"] += species["energy_per_turn"]
    creature["happiness"] += species["happiness_per_turn"]
    keep_stats_in_bounds(creature)

    creature["health"] += compute_health_change(creature)
    keep_stats_in_bounds(creature)

    creature["age"] += 1
