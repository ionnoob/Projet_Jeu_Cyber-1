"""Fonctions utilitaires partagées par les différents modules du jeu."""


def clamp(value, minimum, maximum):
    """Ramène une valeur dans l'intervalle [minimum, maximum]."""
    if value < minimum:
        return minimum
    if value > maximum:
        return maximum
    return value
