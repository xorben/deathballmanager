from domain.team import Team
from domain.match import Match
class Fixture:
    def __init__(self, team_a: Team, team_b: Team):
        self.team_a = team_a
        self.team_b = team_b
        self.played = False
        self.team_a_score = 0
        self.team_b_score = 0
        self.match: Match  | None = None
