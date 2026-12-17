from domain.fixture import Fixture
from datetime import date
from domain.matchday import MatchDay
from config.rules import LeaguePoints

class LeagueTable:
    def __init__(self):
        self.results: dict[date, list[Fixture]] = {}
        self.table = {}
        self.dict_template = {
            'played': 0,
            'wins': 0,
            'losses': 0,
            'draws': 0,
            'goals_for': 0,
            'goals_against': 0,
            'points': 0
        }

    def add_match_day(self, matchday: MatchDay) -> None:
        if matchday.match_day_date not in self.results:
            self.results[matchday.match_day_date] = matchday.fixture_list


    def get_current_league_table_sorted(self) -> dict[str, dict]:
        sorted_table = dict(
            sorted(
                self.table.items(),
                key=lambda item: item[1]["points"],
                reverse=True
            )
        )
        return sorted_table


    def generate_current_league_table(self) -> None:
        self.table = {}
        for matchday_date, fixture_list in self.results.items():
            for fixture in fixture_list:
                if fixture.played != True:
                    continue
                team_a = fixture.team_a
                team_b = fixture.team_b
                draw = False
                winner = None
                loser = None
                team_a_score = fixture.team_a_score
                team_b_score = fixture.team_b_score
                if team_a_score > team_b_score:
                    winner = team_a
                    loser = team_b
                elif team_b_score > team_a_score:
                    winner = team_b
                    loser = team_a
                elif team_a_score == team_b_score:
                    draw = True
                for team in [team_a, team_b]:
                    points = 0
                    if team not in self.table:
                        self.table[team] = self.dict_template.copy()
                    self.table[team]['played'] += 1
                    if winner == team:
                        self.table[team]['wins'] += 1
                        points += LeaguePoints.WIN
                    elif loser == team:
                        self.table[team]['losses'] += 1
                        points += LeaguePoints.LOSS
                    elif draw:
                        self.table[team]['draws'] += 1
                        points += LeaguePoints.DRAW
                    if team == team_a:
                        self.table[team]['goals_for'] += team_a_score
                        self.table[team]['goals_against'] += team_b_score
                    elif team == team_b:
                        self.table[team]['goals_for'] += team_b_score
                        self.table[team]['goals_against'] += team_a_score

                    self.table[team]['points'] += points