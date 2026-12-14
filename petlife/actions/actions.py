"""Les 4 actions principales : feed, play, sleep, heal.

Chaque fct renvoie "ok" si sa a marché, sinon la raison du refus.
Pas de print ici, c'est terminal.py qui affiche les msg.
"""

from petlife import config
from petlife.creature.creature import keep_stats_in_bounds


def feed(creature):
    """Nourrit la creature si elle a faim. Returns "ok" or "not_hungry"."""
    if creature["hunger"] < config.FEED_MIN_HUNGER:
        return "not_hungry"
    creature["hunger"] += config.FEED_HUNGER
    creature["health"] += config.FEED_HEALTH
    # on remet tout entre 0 et 100
    keep_stats_in_bounds(creature)
    return "ok"


def play(creature):
    """Play with the creature if it has enough energy ("ok" ou "too_tired")."""
    if creature["energy"] < config.PLAY_MIN_ENERGY:
        return "too_tired"
    creature["happiness"] += config.PLAY_HAPPINESS
    creature["energy"] += config.PLAY_ENERGY
    creature["hunger"] += config.PLAY_HUNGER
    keep_stats_in_bounds(creature)
    return "ok"


def sleep(creature):
    """Fait dormir la creature si elle est fatigué ("ok" / "not_sleepy")."""
    if creature["energy"] > config.SLEEP_MAX_ENERGY:
        return "not_sleepy"
    creature["energy"] += config.SLEEP_ENERGY
    creature["hunger"] += config.SLEEP_HUNGER
    keep_stats_in_bounds(creature)
    return "ok"


def heal(creature):
    """Soigne la creature sauf si elle est deja en forme ("ok" ou "already_healthy")."""
    if creature["health"] >= config.HEAL_MAX_HEALTH:
        return "already_healthy"
    creature["health"] += config.HEAL_HEALTH
    creature["happiness"] += config.HEAL_HAPPINESS
    keep_stats_in_bounds(creature)
    return "ok"
