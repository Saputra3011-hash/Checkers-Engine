# Checkers Engine

An 8x8 English draughts (checkers) engine in a single Python file, under
4 KB, for the make.fun bounty "The strongest checkers engine in 4 KB of
Python".

- `main.py` — the whole engine: negamax with alpha-beta, a transposition
  table, a capture-only quiescence search, and a fixed 40,000-node budget
  per move (deterministic: no clock, no randomness). It talks to the trial
  env over HTTP (`POST /game`, `/move`, `/resign`).
- Python 3.13, standard library only. It reads no other file of the
  repository.

Local grade (kit practice/trial-0, kit env + scorer): Elo 871-907 across
three runs (4 won, 14-15 drawn, 5-6 lost per 24-game trial).
