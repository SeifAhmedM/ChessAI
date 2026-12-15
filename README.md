# ChessAI

An end-to-end machine learning project: a chess agent that learns from human games
(supervised learning), then improves through self-play (reinforcement learning),
served as a web app.

## Roadmap

1. **Data & EDA**: load Lichess games (PGN), explore ratings, openings, results
2. **Supervised (classic ML)**: predict game outcome / moves from positions
3. **Unsupervised**: cluster playing styles and openings
4. **Neural network**: policy/value network in PyTorch
5. **Reinforcement learning**: self-play improvement
6. **ML engineering**: tests, experiment tracking, reproducible training
7. **Deployment**: FastAPI backend + web frontend

## Project structure

```
data/raw/         downloaded game files (not in git)
data/processed/   cleaned tables (not in git)
notebooks/        exploration notebooks
src/chessai/      project code
tests/            pytest tests
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```
Download `lichess_db_standard_rated_2013-01.pgn.zst` from [database.lichess.org](https://database.lichess.org) into `data/raw/`.