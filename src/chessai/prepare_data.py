"""Build the clean games table from the raw Lichess file."""

from pathlib import Path

from chessai.data import games_to_dataframe, read_games

PROJECT_DIR = Path(__file__).resolve().parents[2]
RAW_PATH = PROJECT_DIR / "data" / "raw" / "lichess_db_standard_rated_2013-01.pgn.zst"
OUTPUT_PATH = PROJECT_DIR / "data" / "processed" / "games_2013-01.parquet"


def main():
    df = games_to_dataframe(read_games(RAW_PATH))
    df.to_parquet(OUTPUT_PATH, index=False)
    print(f"Saved {len(df)} games to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()