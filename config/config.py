MAIN_STAT_BASE = ["EM", "HP", "DEF", "ATK"]
MAIN_STAT_RELOGIO = MAIN_STAT_BASE + ["ER"]
MAIN_STAT_CALICE = MAIN_STAT_RELOGIO + [
    "HYDRO",
    "PHYSICAL",
    "PYRO",
    "ELECTRO",
    "GEO",
    "DENDRO",
    "CRYO",
    "ANEMO",
]
MAIN_STAT_TIARA = MAIN_STAT_BASE + ["CD", "CR", "HB"]

SUBSTATS = [
    "HP",
    "HP_FLAT",
    "ATK_FLAT",
    "ATK",
    "DEF_FLAT",
    "DEF",
    "ER",
    "EM",
    "CR",
    "CD",
]

# VALORES

MAINS_STATS_VALORES = {
    "EM": 186,
    "HP": 46.60,
    "DEF": 58.30,
    "ATK": 46.60,
    "ER": 51.80,
    "HB": 35.90,
    "PYRO": 46.60,
    "HYDRO": 46.60,
    "PHYSICAL": 46.60,
    "ELECTRO": 46.60,
    "GEO": 46.60,
    "DENDRO": 46.60,
    "CRYO": 46.60,
    "ANEMO": 46.60,
    "CR": 31.10,
    "CD": 62.20,
}

SUBSTATS_VALORES = {
    "HP_FLAT": (209, 239, 268, 298),
    "HP": (4.08, 4.66, 5.25, 5.83),
    "ATK_FLAT": (13, 14, 15, 17),
    "ATK": (4.08, 4.66, 5.25, 5.83),
    "DEF_FLAT": (16, 18, 20, 23),
    "DEF": (5.10, 5.83, 6.56, 7.29),
    "ER": (4.53, 5.18, 5.83, 6.48),
    "EM": (16, 18, 20, 23),
    "CR": (2.72, 3.11, 3.50, 3.89),
    "CD": (5.44, 6.22, 6.99, 7.77),
}

SLOTS = ["FLOR", "PENA", "RELOGIO", "CALICE", "TIARA"]
