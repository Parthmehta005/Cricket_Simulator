"""MI and CSK as they were before the IPL 2027 squads, frozen for the captain tests.

Those tests check specific players (the default bowler, who is hidden, who the
arrow keys land on), so they play with these fixed squads and their bowling
orders. Roster changes in teams.py then never break them.
"""
import match_simulator as m
import teams
from models import Player

_real_get_teams = teams.get_teams
_real_get_bowling_order = teams.get_bowling_order

BOWLING_ORDERS = {
    "MI": "CACBCACDFDEBDFDEABAB",
    "CSK": "BDCBDCAEAFDAEAEDBCBC",
}


def _squads():
    return {
        "MI": [
            Player("D Kock", 7.5, 0.5, "bat", "spin"),
            Player("S Rohit", 8.4, 0.8, "bat", "spin"),
            Player("V Tilak", 8.5, 0.9, "bat", "spin"),
            Player("Y Suryakumar", 8.8, 1.2, "bat", "spin"),
            Player("W Jacks", 7.5, 2.8, "ar", "spin"),
            Player("P Hardik", 8.3, 7.4, "ar", "pace"), # F
            Player("A Ghazanfar", 3.6, 7.6, "bowl", "spin"), # D
            Player("S Thakur", 3.2, 7.5, "bowl", "pace"), # E
            Player("D Chahar", 2.3, 7.8, "bowl", "pace"), # C
            Player("T Boult", 1.1, 8.5, "bowl", "pace"), # B
            Player("J Bumrah", 1.0, 9.5, "bowl", "pace"), # A
        ],
        "CSK": [
            Player("A Mhatre", 7.6, 0.7, "bat", "spin"),
            Player("S Samson", 8.7, 1.0, "bat", "spin"),
            Player("R Gaikwad", 8.5, 0.9, "bat", "spin"),
            Player("D Brevis", 8.4, 2.1, "bat", "spin"),
            Player("S Dube", 8.1, 5.2, "ar", "pace"), # F
            Player("P Veer", 5.8, 5.5, "ar", "spin"), # E
            Player("M Dhoni", 7.4, 0.9, "bat", "pace"),
            Player("N Ellis", 2.4, 7.8, "bowl", "pace"), # B
            Player("M Henry", 1.6, 7.5, "bowl", "pace"), # D
            Player("A Noor", 1.4, 8.9, "bowl", "spin"), # A
            Player("A Khaleel", 1.0, 7.6, "bowl", "pace"), # C
        ],
    }


def get_teams():
    """All squads from teams.py, with MI and CSK swapped for the frozen ones (fresh objects each call)."""
    return {**_real_get_teams(), **_squads()}


def get_bowling_order(team_name):
    return BOWLING_ORDERS.get(team_name) or _real_get_bowling_order(team_name)


def use_frozen_squads(monkeypatch):
    """Make the match engine play MI and CSK with the frozen squads and bowling orders."""
    monkeypatch.setattr(m, "get_teams", get_teams)
    monkeypatch.setattr(m, "get_bowling_order", get_bowling_order)
