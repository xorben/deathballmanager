from domain.fixture import Fixture
from domain.matchday import MatchDay
from domain.player import Player
from domain.season import Season
from domain.team import Team
from domain.zones import Zone
from domain.career_stats import CareerStats
import json
from datetime import date, timedelta

def load_teams() -> list[Team]:
    with open("data/teams.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    team_list = []
    # creating teams
    for t in data["teams"]:
        new_team = Team(t["name"])
        for p in t["players"]:
            player = Player(
                            p["hp"],
                            p["xp"],
                            p["name"],
                            p["basic_strength"],
                            p["player_id"],
                            p["basic_max_hp"],
                            p["level"],
                            Zone[p["position"]],
                            p["age"],
                            CareerStats()
            )
            new_team.add_player_to_team(player)
        # Add player to position in match team
        for pos, pid in t["formation"].items():
            for tmp_p in new_team.players:
                if tmp_p.player_id in pid:
                    new_team.add_player_to_match_team(tmp_p)
        team_list.append(new_team)
    return team_list


# creating pairs
def generate_season(team_list: list) -> Season:
    pair_list = []
    fixture_list = []
    season = Season()
    match_day_list = []

    for _ in range(len(team_list) - 1):
        for i in range(len(team_list) // 2):
            t1 = team_list[i]
            t2 = team_list[-i - 1]
            pair_list.append([t1, t2])
        team_list.insert(1, team_list.pop())
    pair_list += [[t2, t1] for t1, t2 in pair_list]

    # creating fixtures
    for idx, elm in enumerate(pair_list):
        fixture_list.append(Fixture(elm[0], elm[1]))

    # creating match days
    match_date = date(2185, 1, 1)
    match_date += timedelta(days=7)
    c = 0
    for fixture in fixture_list:
        if c == 0:
            m = MatchDay(match_date)
            m.add_new_fixture(fixture)
            c += 1
        elif c in (1,2,3):
            m.add_new_fixture(fixture)
            c += 1
        elif c == 4:
            c = 0
            m.add_new_fixture(fixture)
            match_date += timedelta(days=7)
            match_day_list.append(m)

    # show matches
    for match in match_day_list:
        season.add_new_match_day(match)
        for f in match.fixture_list:
            print(match.match_day_date, f.team_a.name, f.team_b.name)

    return season