from domain.fixture import Fixture
from domain.league import League
from domain.matchday import MatchDay
from domain.player import Player
from domain.season import Season
from domain.team import Team
from domain.zones import Zone
from engine import match_processor
from domain.match import Match
from domain.career_stats import CareerStats
import config.implants as implants
import json
from datetime import date, timedelta
import engine.season_generator as season_generator
from domain.league_table import LeagueTable

#Generate league
league = League()
team_list = season_generator.load_teams()
league.add_team_list(team_list)
season = season_generator.generate_season(league.team_list)
league.add_new_season(season)
league_table = LeagueTable()

# Process single fixture
for y, s in league.season_dict.items():
    for md in s.match_day_list:
        for f in md.fixture_list:
            if f.played == False:
                f.team_a.score = 0
                f.team_b.score = 0
                print(y, f.team_a.name, f.team_b.name)
                match = Match(f.team_a, f.team_b)
                f.match = match
                match_processor.process_match(match)
                f.team_a_score = f.team_a.score
                f.team_b_score = f.team_b.score
                f.played = True
        league_table.add_match_day(md)
# Create League Table
league_table.generate_current_league_table()
for idx, (team, t_dict) in enumerate(league_table.get_current_league_table_sorted().items()):
    print(idx+1, team.name, t_dict)