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

league = League()
team_list = season_generator.load_teams()
league.add_team_list(team_list)

season = season_generator.generate_season(league.team_list)



