"""Read Chess games from Lichess PGN Files."""
import io

import chess.pgn
import pandas as pd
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


def games_to_dataframe(games):
    """Turn games into a clean table with one row per game."""
    rows = []
    for game in games:
        headers = game.headers
        rows.append({
            "white_elo": headers.get("WhiteElo"),
            "black_elo": headers.get("BlackElo"),
            "result": headers.get("Result"),
            "event": headers.get("Event"),
            "time_control": headers.get("TimeControl"),
            "eco": headers.get("ECO"),
            "opening": headers.get("Opening"),
            "termination": headers.get("Termination"),
            "num_plies": len(list(game.mainline_moves())),
        })

    df = pd.DataFrame(rows)
    df["white_elo"] = pd.to_numeric(df["white_elo"], errors="coerce")
    df["black_elo"] = pd.to_numeric(df["black_elo"], errors="coerce")
    df = df.dropna(subset=["white_elo", "black_elo"]).reset_index(drop=True)

    df["elo_diff"] = df["white_elo"] - df["black_elo"]
    df["game_type"] = df["event"].str.extract(r"(Bullet|Blitz|Classical|Correspondence)")
    df["opening_family"] = df["opening"].str.split(":").str[0]
    return df