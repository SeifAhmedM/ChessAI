"""Features computed from the chess board."""

import chess

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
}


def material_diff(board):
    """White material minus black material."""
    total = 0
    for piece_type, value in PIECE_VALUES.items():
        total += value * len(board.pieces(piece_type, chess.WHITE))
        total -= value * len(board.pieces(piece_type, chess.BLACK))
    return total


def material_after(game, plies):
    """Material difference after a number of plies, or None if the game ended sooner."""
    moves = list(game.mainline_moves())
    if len(moves) < plies:
        return None

    board = game.board()
    for move in moves[:plies]:
        board.push(move)
    return material_diff(board)