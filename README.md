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

## Results so far

Data: 121,114 rated games from Lichess, January 2013.

### Phase 1: what the data shows

- White wins 51%, Black 46%, draws 3%.
- The higher-rated player wins 64% of games.
- White's win rate rises from 12% (Black 400+ points stronger) to 93% (White 400+ points stronger).
- Bullet games end on time in 55% of cases, Classical in 18%.

### Phase 2: predicting who wins (draws removed)

| Model | Features | Accuracy |
|---|---|---|
| Always predict White | none | 52.9% |
| Higher-rated player wins | `elo_diff` | 66.1% |
| Logistic regression | `elo_diff` | 66.4% |
| Logistic regression | `elo_diff`, `game_type`, `white_elo` | 66.1% |
| **Logistic regression** | **`elo_diff`, material after 30 plies** | **68.2%** |
| Random forest (default) | same | 62.3% (overfits) |
| Random forest (`max_depth=5`) | same | 67.9% |
| Gradient boosting | same | 68.0% |

The first three rows use a held-out 20% test split. The rest use 5-fold cross-validation.

**What I learned**

- A simple rule is a strong baseline: any model has to beat 66%, not 53%.
- New information helps more than more columns: game type and rating level added nothing, material balance added 2 points.
- With two features and a near-linear pattern, logistic regression beat tree models.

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
Build the clean table and run the tests:

```bash
python -m chessai.prepare_data
python -m pytest
```