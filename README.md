# Futoshiki Blitz: Fastest Inequality Grid Solver

[![make.fun competition](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/Saripudin7/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/Saripudin7/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Python entry for the [make.fun](https://make.fun/) competition
"Futoshiki Blitz: Fastest Inequality Grid Solver". It reads the batch
of puzzles from the single file in `/input` and writes the solved
grids to `/output/<id>.out`, one row of space-separated integers per
grid row, puzzles in input order.

`main.py` keeps a bitmask domain per cell. Propagation removes a placed
value from its row/column peers and carries inequality bounds through
still-empty cells: a cell that must be smaller than another caps that
other cell from below by its own minimum, and vice versa. Search then
branches on the smallest remaining domain (MRV), so each unique
solution is reached with almost no backtracking. Peer lists are built
once per board size and reused across the batch.

Run it with:

```sh
python3 -P -s main.py
```
