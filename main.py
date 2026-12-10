from domain.fixture import Fixture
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

team_list = season_generator.load_teams()
season = season_generator.generate_season(team_list)



