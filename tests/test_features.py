import io

import chess
import chess.pgn

from chessai.features import material_after, material_diff

SCANDINAVIAN = "1. e4 d5 2. exd5 Qxd5 *"


def make_game(pgn_text):
    return chess.pgn.read_game(io.StringIO(pgn_text))


def test_start_position_is_equal():
    assert material_diff(chess.Board()) == 0


def test_material_changes_after_captures():
    game = make_game(SCANDINAVIAN)

    assert material_after(game, 3) == 1
    assert material_after(game, 4) == 0


def test_returns_none_when_game_is_too_short():
    game = make_game(SCANDINAVIAN)

    assert material_after(game, 10) is None