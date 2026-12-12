"""Les trois espèces de créatures et l'évolution de leurs besoins."""

from petlife import config

FENRIR = {
    "name": "Fenrir",
    "animal": "Loup",
    "description": "a besoin de jouer souvent",
    "hunger_per_turn": config.FENRIR_HUNGER_PER_TURN,
    "energy_per_turn": config.FENRIR_ENERGY_PER_TURN,
    "happiness_per_turn": config.FENRIR_HAPPINESS_PER_TURN,
}

RAKAN = {
    "name": "Rakan",
    "animal": "Renard",
    "description": "a besoin de plus d'attention",
    "hunger_per_turn": config.RAKAN_HUNGER_PER_TURN,
    "energy_per_turn": config.RAKAN_ENERGY_PER_TURN,
    "happiness_per_turn": config.RAKAN_HAPPINESS_PER_TURN,
}

NYX = {
    "name": "Nyx",
    "animal": "Chat",
    "description": "a besoin de se reposer souvent",
    "hunger_per_turn": config.NYX_HUNGER_PER_TURN,
    "energy_per_turn": config.NYX_ENERGY_PER_TURN,
    "happiness_per_turn": config.NYX_HAPPINESS_PER_TURN,
}

ALL_SPECIES = [FENRIR, RAKAN, NYX]
