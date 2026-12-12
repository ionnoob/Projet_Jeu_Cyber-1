"""Constantes du jeu PetLife.

Toutes les valeurs numériques du jeu sont regroupées ici. Elles doivent rester
identiques à celles documentées dans docs/rules.md.
"""

# --- Limites des caractéristiques ---
STAT_MIN = 0
STAT_MAX = 100

# --- Valeurs de départ (identiques pour toutes les espèces) ---
START_HUNGER = 30
START_ENERGY = 70
START_HAPPINESS = 60
START_HEALTH = 80
START_AGE = 0

# --- Nom de la créature ---
NAME_MAX_LENGTH = 12
NAME_ALLOWED_SYMBOLS = " -'."

# --- Évolution des besoins à chaque tour, par espèce ---
FENRIR_HUNGER_PER_TURN = 5
FENRIR_ENERGY_PER_TURN = -4
FENRIR_HAPPINESS_PER_TURN = -6

RAKAN_HUNGER_PER_TURN = 7
RAKAN_ENERGY_PER_TURN = -5
RAKAN_HAPPINESS_PER_TURN = -4

NYX_HUNGER_PER_TURN = 5
NYX_ENERGY_PER_TURN = -8
NYX_HAPPINESS_PER_TURN = -3

# --- Action : nourrir ---
FEED_HUNGER = -30
FEED_HEALTH = 5
FEED_MIN_HUNGER = 20          # refusé si faim < 20

# --- Action : jouer ---
PLAY_HAPPINESS = 20
PLAY_ENERGY = -20
PLAY_HUNGER = 10
PLAY_MIN_ENERGY = 20          # refusé si énergie < 20

# --- Action : dormir ---
SLEEP_ENERGY = 40
SLEEP_HUNGER = 10
SLEEP_MAX_ENERGY = 80         # refusé si énergie > 80

# --- Action : soigner ---
HEAL_HEALTH = 25
HEAL_HAPPINESS = -5
HEAL_MAX_HEALTH = 90          # refusé si santé >= 90

# --- Évolution de la santé à chaque tour (effets cumulables) ---
STARVING_MIN_HUNGER = 80      # faim >= 80
STARVING_HEALTH = -5
EXHAUSTED_MAX_ENERGY = 10     # énergie <= 10
EXHAUSTED_HEALTH = -5
SAD_MAX_HAPPINESS = 15        # bonheur <= 15
SAD_HEALTH = -3
WELL_MAX_HUNGER = 50          # tout va bien si faim <= 50,
WELL_MIN_ENERGY = 30          # énergie >= 30
WELL_MIN_HAPPINESS = 40       # et bonheur >= 40
WELL_HEALTH = 2
