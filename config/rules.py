from enum import IntEnum

class Xp(IntEnum):
    DUEL_WIN = 2,
    GOAL = 3,
    MATCH_WIN = 5,
    KO = 6

class LeaguePoints(IntEnum):
    WIN = 3
    DRAW = 1
    LOSS = 0