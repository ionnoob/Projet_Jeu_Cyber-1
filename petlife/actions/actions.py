"""Les quatre actions principales : nourrir, jouer, dormir et soigner.

Chaque action est d'abord vérifiée (est-elle autorisée ?), puis appliquée.
Ce module n'affiche rien : il renvoie un résultat que l'affichage interprète.
"""

from enum import Enum, auto

from petlife import config
from petlife.creature.creature import Creature


class Action(Enum):
    """Les actions principales que le joueur peut réaliser."""

    FEED = auto()
    PLAY = auto()
    SLEEP = auto()
    HEAL = auto()


class ActionResult(Enum):
    """Résultat d'une action : réussie ou raison du refus."""

    OK = auto()
    NOT_HUNGRY = auto()
    TOO_TIRED = auto()
    NOT_SLEEPY = auto()
    ALREADY_HEALTHY = auto()


def check_action(action: Action, creature: Creature) -> ActionResult:
    """Vérifie si l'action est autorisée vu l'état actuel de la créature."""
    if action is Action.FEED and creature.hunger < config.FEED_MIN_HUNGER:
        return ActionResult.NOT_HUNGRY
    if action is Action.PLAY and creature.energy < config.PLAY_MIN_ENERGY:
        return ActionResult.TOO_TIRED
    if action is Action.SLEEP and creature.energy > config.SLEEP_MAX_ENERGY:
        return ActionResult.NOT_SLEEPY
    if action is Action.HEAL and creature.health >= config.HEAL_MAX_HEALTH:
        return ActionResult.ALREADY_HEALTHY
    return ActionResult.OK


def apply_action(action: Action, creature: Creature) -> None:
    """Applique les effets de l'action sur les caractéristiques de la créature."""
    if action is Action.FEED:
        creature.hunger += config.FEED_HUNGER
        creature.health += config.FEED_HEALTH
    elif action is Action.PLAY:
        creature.happiness += config.PLAY_HAPPINESS
        creature.energy += config.PLAY_ENERGY
        creature.hunger += config.PLAY_HUNGER
    elif action is Action.SLEEP:
        creature.energy += config.SLEEP_ENERGY
        creature.hunger += config.SLEEP_HUNGER
    elif action is Action.HEAL:
        creature.health += config.HEAL_HEALTH
        creature.happiness += config.HEAL_HAPPINESS
    creature.keep_stats_in_bounds()


def perform_action(action: Action, creature: Creature) -> ActionResult:
    """Réalise l'action si elle est autorisée et renvoie le résultat."""
    result = check_action(action, creature)
    if result is ActionResult.OK:
        apply_action(action, creature)
    return result
