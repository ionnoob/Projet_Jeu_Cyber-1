"""Les 3 especes (des dicos) et comment leurs besoins evoluent a chaque tour."""

from petlife import config

# Fenrir = le loup, a besoin de jouer svt (bonheur baisse x2)
FENRIR = {
    "name": "Fenrir",
    "animal": "Loup",
    "description": "a besoin de jouer souvent",
    "hunger_per_turn": config.FENRIR_HUNGER_PER_TURN,
    "energy_per_turn": config.FENRIR_ENERGY_PER_TURN,
    "happiness_per_turn": config.FENRIR_HAPPINESS_PER_TURN,
}

# Rakan = fox, needs more attention (everything goes down a bit faster)
RAKAN = {
    "name": "Rakan",
    "animal": "Renard",
    "description": "a besoin de plus d'attention",
    "hunger_per_turn": config.RAKAN_HUNGER_PER_TURN,
    "energy_per_turn": config.RAKAN_ENERGY_PER_TURN,
    "happiness_per_turn": config.RAKAN_HAPPINESS_PER_TURN,
}

# Nyx = le chat, dort bcp (energie baisse x2)
NYX = {
    "name": "Nyx",
    "animal": "Chat",
    "description": "a besoin de se reposer souvent",
    "hunger_per_turn": config.NYX_HUNGER_PER_TURN,
    "energy_per_turn": config.NYX_ENERGY_PER_TURN,
    "happiness_per_turn": config.NYX_HAPPINESS_PER_TURN,
}

# meme ordre que dans le menu (1, 2, 3)
ALL_SPECIES = [FENRIR, RAKAN, NYX]
