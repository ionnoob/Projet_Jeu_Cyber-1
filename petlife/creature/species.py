"""Les trois espèces de créatures et l'évolution de leurs besoins."""

from dataclasses import dataclass

from petlife import config


@dataclass(frozen=True)
class Species:
    """Une espèce : son nom, son animal, sa particularité et ses besoins par tour."""

    name: str
    animal: str
    description: str
    hunger_per_turn: int
    energy_per_turn: int
    happiness_per_turn: int


FENRIR = Species(
    name="Fenrir",
    animal="Loup",
    description="a besoin de jouer souvent",
    hunger_per_turn=config.FENRIR_HUNGER_PER_TURN,
    energy_per_turn=config.FENRIR_ENERGY_PER_TURN,
    happiness_per_turn=config.FENRIR_HAPPINESS_PER_TURN,
)

RAKAN = Species(
    name="Rakan",
    animal="Renard",
    description="a besoin de plus d'attention",
    hunger_per_turn=config.RAKAN_HUNGER_PER_TURN,
    energy_per_turn=config.RAKAN_ENERGY_PER_TURN,
    happiness_per_turn=config.RAKAN_HAPPINESS_PER_TURN,
)

NYX = Species(
    name="Nyx",
    animal="Chat",
    description="a besoin de se reposer souvent",
    hunger_per_turn=config.NYX_HUNGER_PER_TURN,
    energy_per_turn=config.NYX_ENERGY_PER_TURN,
    happiness_per_turn=config.NYX_HAPPINESS_PER_TURN,
)

ALL_SPECIES = (FENRIR, RAKAN, NYX)
