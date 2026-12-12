"""Les quatre actions principales : nourrir, jouer, dormir et soigner.

Chaque action renvoie "ok" si elle a été réalisée, ou la raison du refus.
Ce module n'affiche rien : c'est le terminal qui affiche les messages.
"""

from petlife import config
from petlife.creature.creature import keep_stats_in_bounds


def feed(creature):
    """Nourrit la créature si elle a faim. Renvoie "ok" ou "not_hungry"."""
    if creature["hunger"] < config.FEED_MIN_HUNGER:
        return "not_hungry"
    creature["hunger"] += config.FEED_HUNGER
    creature["health"] += config.FEED_HEALTH
    keep_stats_in_bounds(creature)
    return "ok"


def play(creature):
    """Joue avec la créature si elle a assez d'énergie. Renvoie "ok" ou "too_tired"."""
    if creature["energy"] < config.PLAY_MIN_ENERGY:
        return "too_tired"
    creature["happiness"] += config.PLAY_HAPPINESS
    creature["energy"] += config.PLAY_ENERGY
    creature["hunger"] += config.PLAY_HUNGER
    keep_stats_in_bounds(creature)
    return "ok"


def sleep(creature):
    """Fait dormir la créature si elle est fatiguée. Renvoie "ok" ou "not_sleepy"."""
    if creature["energy"] > config.SLEEP_MAX_ENERGY:
        return "not_sleepy"
    creature["energy"] += config.SLEEP_ENERGY
    creature["hunger"] += config.SLEEP_HUNGER
    keep_stats_in_bounds(creature)
    return "ok"


def heal(creature):
    """Soigne la créature si elle n'est pas en pleine forme. Renvoie "ok" ou "already_healthy"."""
    if creature["health"] >= config.HEAL_MAX_HEALTH:
        return "already_healthy"
    creature["health"] += config.HEAL_HEALTH
    creature["happiness"] += config.HEAL_HAPPINESS
    keep_stats_in_bounds(creature)
    return "ok"
