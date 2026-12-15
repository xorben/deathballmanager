from domain.league_table import LeagueTable
from domain.matchday import MatchDay

class Season:
    def __init__(self):
        self.match_day_list: list[MatchDay] = []
        self.league_table: list[LeagueTable] = []


    def add_new_match_day(self, match_day: MatchDay) -> None:
        if match_day not in self.match_day_list:
            self.match_day_list.append(match_day)