"""Fonctions utilitaires partagées par les différents modules du jeu."""


def clamp(value: int, minimum: int, maximum: int) -> int:
    """Ramène une valeur dans l'intervalle [minimum, maximum]."""
    return max(minimum, min(maximum, value))
