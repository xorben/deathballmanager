from domain.fixture import Fixture
from datetime import date
from domain.matchday import MatchDay
class LeagueTable:
    def __init__(self):
        self.results: dict[date, list[Fixture]] = {}


    def add_match_day(self, matchday: MatchDay) -> None:
        pass


    def get_current_league_table(self) -> list:
        pass