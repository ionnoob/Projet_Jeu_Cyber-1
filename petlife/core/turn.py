"""Passage d'un tour : évolution automatique des besoins de la créature."""

from petlife import config
from petlife.creature.creature import Creature


def compute_health_change(creature: Creature) -> int:
    """Calcule la variation de santé du tour selon l'état de la créature."""
    change = 0
    if creature.hunger >= config.STARVING_MIN_HUNGER:
        change += config.STARVING_HEALTH
    if creature.energy <= config.EXHAUSTED_MAX_ENERGY:
        change += config.EXHAUSTED_HEALTH
    if creature.happiness <= config.SAD_MAX_HAPPINESS:
        change += config.SAD_HEALTH
    is_doing_well = (
        creature.hunger <= config.WELL_MAX_HUNGER
        and creature.energy >= config.WELL_MIN_ENERGY
        and creature.happiness >= config.WELL_MIN_HAPPINESS
    )
    if is_doing_well:
        change += config.WELL_HEALTH
    return change


def advance_turn(creature: Creature) -> None:
    """Fait passer un tour : besoins selon l'espèce, puis santé, puis âge + 1."""
    species = creature.species
    creature.hunger += species.hunger_per_turn
    creature.energy += species.energy_per_turn
    creature.happiness += species.happiness_per_turn
    creature.keep_stats_in_bounds()

    creature.health += compute_health_change(creature)
    creature.keep_stats_in_bounds()

    creature.age += 1
