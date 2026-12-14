"""Constantes du jeu, toute les valeurs numeriques sont ici.

Doit rester pareil que docs/rules.md !!
"""

# limites des stats
STAT_MIN = 0
STAT_MAX = 100

# valeurs de depart (pareil pr les 3 especes)
START_HUNGER = 30
START_ENERGY = 70
START_HAPPINESS = 60
START_HEALTH = 80
START_AGE = 0

# nom de la creature, max 12 char comme les surnoms pokemon
NAME_MAX_LENGTH = 12
NAME_ALLOWED_SYMBOLS = " -'."

# needs per turn for each species
FENRIR_HUNGER_PER_TURN = 5
FENRIR_ENERGY_PER_TURN = -4
FENRIR_HAPPINESS_PER_TURN = -6

RAKAN_HUNGER_PER_TURN = 7
RAKAN_ENERGY_PER_TURN = -5
RAKAN_HAPPINESS_PER_TURN = -4

NYX_HUNGER_PER_TURN = 5
NYX_ENERGY_PER_TURN = -8
NYX_HAPPINESS_PER_TURN = -3

# --- Feed (nourrir) ---
FEED_HUNGER = -30
FEED_HEALTH = 5
FEED_MIN_HUNGER = 20          # refusé si faim < 20

# --- Play ---
PLAY_HAPPINESS = 20
PLAY_ENERGY = -20
PLAY_HUNGER = 10
PLAY_MIN_ENERGY = 20          # refused if energy < 20

# --- Sleep (dormir) ---
SLEEP_ENERGY = 40
SLEEP_HUNGER = 10
SLEEP_MAX_ENERGY = 80         # refuse si energie > 80

# --- Heal / soigner ---
HEAL_HEALTH = 25
HEAL_HAPPINESS = -5
HEAL_MAX_HEALTH = 90          # pas possible si santé >= 90

# santé a chaque tour (sa s'additionne)
STARVING_MIN_HUNGER = 80      # faim >= 80
STARVING_HEALTH = -5
EXHAUSTED_MAX_ENERGY = 10     # energie <= 10
EXHAUSTED_HEALTH = -5
SAD_MAX_HAPPINESS = 15        # bonheur <= 15
SAD_HEALTH = -3
WELL_MAX_HUNGER = 50          # tt va bien si faim <= 50,
WELL_MIN_ENERGY = 30          # energie >= 30
WELL_MIN_HAPPINESS = 40       # et bonheur >= 40
WELL_HEALTH = 2
