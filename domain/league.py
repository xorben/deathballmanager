from domain.season import Season
from domain.team import Team
import config.settings as settings

class League:
    def __init__(self):
        self.season_dict = {}
        self.team_list = []
        self.season_year = settings.START_YEAR

    def add_new_season(self, season: Season) -> None:
        self.season_year += 1
        self.season_dict[self.season_year] = season


    def add_new_team(self, team: Team) -> None:
        if team not in self.team_list:
            self.team_list.append(team)


    def add_team_list(self, team_list: list[Team]) -> None:
        if len(self.team_list) == 0:
            self.team_list = team_list.copy()