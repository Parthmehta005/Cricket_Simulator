import pytest

from match_simulator import generate_bowling_order
from models import ROLES, STYLES, Player
from teams import BOWLING_ORDERS, bowling_order_problems, get_bowler_ranking, get_player, get_teams

TEAMS = get_teams()


@pytest.mark.parametrize("team_name", TEAMS.keys())
def test_team_has_valid_squad(team_name):
    players = TEAMS[team_name]
    assert len(players) == 11
    assert len({p.name for p in players}) == 11, "duplicate player names"
    for p in players:
        assert 0 <= p.batting <= 10, p.name
        assert 0 <= p.bowling <= 10, p.name
        assert p.role in ROLES, p.name
        assert p.style in STYLES, p.name


def test_player_names_unique_across_squads():
    names = [p.name for squad in TEAMS.values() for p in squad]
    assert len(names) == len(set(names))
    assert get_player("J Bumrah").style == "pace"
    assert get_player("Nobody") is None


@pytest.mark.parametrize("team_name", TEAMS.keys())
def test_pure_batters_do_not_bowl(team_name):
    """A player labelled 'bat' getting overs means the label or the order is wrong."""
    order = generate_bowling_order(TEAMS[team_name], BOWLING_ORDERS.get(team_name))
    batters = sorted({p.name for p in order if p.role == "bat"})
    assert not batters, f"{team_name}: batters in bowling order: {batters}"


@pytest.mark.parametrize("team_name, order", BOWLING_ORDERS.items())
def test_bowling_order_is_legal(team_name, order):
    assert team_name in TEAMS, f"bowling order for unknown team {team_name}"
    assert bowling_order_problems(TEAMS[team_name], order) == []


@pytest.mark.parametrize("order, expected", [
    ({"Bob": [1, 3, 5, 7, 9]}, "5 overs"),
    ({"Bob": [1, 2]}, "consecutive overs at 1-2"),
    ({"Bob": [1], "Amy": [1]}, "over 1 is given to both"),
    ({"Nobody": [1]}, "Nobody is not in the squad"),
    ({"Cat": [1]}, "Cat is labelled 'bat'"),
    ({"Bob": [21]}, "outside 1-20"),
    ({"Bob": [1]}, "no bowler for over(s) [2, 3"),
])
def test_bowling_order_problems_are_reported(order, expected):
    team = [Player("Bob", 5, 9, "bowl", "pace"), Player("Amy", 5, 8, "bowl", "spin"),
            Player("Cat", 9, 1, "bat", "spin")]
    problems = bowling_order_problems(team, order)
    assert any(expected in p for p in problems), problems


def test_invalid_order_falls_back_to_default():
    team = TEAMS["MI"]
    default = generate_bowling_order(team)
    assert generate_bowling_order(team, {"Nobody": list(range(1, 21))}) == default


def test_bowler_ranking_sorts_by_skill_then_name():
    team = [Player(n, 5, b, "bowl", "pace") for n, b in [("Zed", 7), ("Amy", 7), ("Bob", 9), ("Cat", 1)]]
    ranking = get_bowler_ranking(team)
    assert [ranking[k].name for k in "ABCD"] == ["Bob", "Amy", "Zed", "Cat"]


@pytest.mark.parametrize("custom", [None, BOWLING_ORDERS["MI"]])
def test_generate_bowling_order_returns_20_overs(custom):
    team = TEAMS["MI"]
    order = generate_bowling_order(team, custom)
    assert len(order) == 20
    assert all(p in team for p in order)
