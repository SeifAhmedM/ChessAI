import io

import chess.pgn

from chessai.data import games_to_dataframe

GOOD_GAME = """
[Event "Rated Classical game"]
[Result "1-0"]
[WhiteElo "1639"]
[BlackElo "1403"]
[Opening "French Defense: Normal Variation"]

1. e4 e6 2. d4 1-0
"""

MISSING_ELO_GAME = """
[Event "Rated Blitz game"]
[Result "0-1"]
[WhiteElo "?"]
[BlackElo "1500"]
[Opening "Sicilian Defense"]

1. e4 c5 0-1
"""


def make_game(pgn_text):
    return chess.pgn.read_game(io.StringIO(pgn_text.strip()))


def test_adds_useful_columns():
    df = games_to_dataframe([make_game(GOOD_GAME)])

    assert df.loc[0, "elo_diff"] == 236
    assert df.loc[0, "game_type"] == "Classical"
    assert df.loc[0, "opening_family"] == "French Defense"
    assert df.loc[0, "num_plies"] == 3


def test_drops_games_with_missing_elo():
    df = games_to_dataframe([make_game(GOOD_GAME), make_game(MISSING_ELO_GAME)])

    assert len(df) == 1