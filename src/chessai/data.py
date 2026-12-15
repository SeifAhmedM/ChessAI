"""Read Chess games from Lichess PGN Files."""
import io

import chess.pgn
import zstandard

def read_games(path, max_games=None):
    """Yield games one at a time from a .pgn.zst file."""
    with open(path, "rb") as compressed_file:
        decompressor = zstandard.ZstdDecompressor()
        with decompressor.stream_reader(compressed_file) as reader:
            text_stream = io.TextIOWrapper(reader, encoding="utf-8")

            count = 0
            while max_games is None or count < max_games:
                game = chess.pgn.read_game(text_stream)
                if game is None:
                    break
                yield game
                count += 1