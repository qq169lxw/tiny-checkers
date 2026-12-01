# tiny-checkers

An 8x8 English draughts engine in under 4 KB of Python: alpha-beta search with
a fixed 32,000-node budget, Zobrist transposition table, capture-first ordering,
killer and history heuristics, capture quiescence, and a material + piece-square
evaluation with endgame amplification. It plays the make.fun house ladder through
the env at MAKEFUN_ENV_URL. Deterministic: no clock, no unseeded randomness.
