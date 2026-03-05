# random_move_sim.py — 20 Test Cases

This file lists 20 runnable test cases for `random_move_sim.py` (run from the project root). Ensure `objects + humans + 1 <= grid_size * grid_size` for feasible placements.

Each case shows the command and a short intent note.

1) Minimal grid, nothing to collect

```
python "Lab-4/test_mod/random_move_sim.py" --trials 1 --grid-size 1 --objects 0 --humans 0 --max-steps 1
```

2) Tiny grid, single object

```
python "Lab-4/test_mod/random_move_sim.py" --trials 1 --grid-size 2 --objects 1 --humans 0 --max-steps 10
```

3) A* triggers on human encounter (multiple trials)

```
python "Lab-4/test_mod/random_move_sim.py" --trials 5 --grid-size 5 --objects 1 --humans 1 --max-steps 50
```

4) No objects — simulation should finish immediately without collections

```
python "Lab-4/test_mod/random_move_sim.py" --trials 10 --grid-size 10 --objects 0 --humans 3 --max-steps 100
```

5) No humans — pure random walk collection

```
python "Lab-4/test_mod/random_move_sim.py" --trials 10 --grid-size 10 --objects 5 --humans 0 --max-steps 100
```

6) Larger grid, medium load

```
python "Lab-4/test_mod/random_move_sim.py" --trials 50 --grid-size 20 --objects 10 --humans 5 --max-steps 200
```

7) Many humans relative to objects — exercise fallback greedy behavior

```
python "Lab-4/test_mod/random_move_sim.py" --trials 100 --grid-size 10 --objects 9 --humans 10 --max-steps 500
```

8) High object density, no humans

```
python "Lab-4/test_mod/random_move_sim.py" --trials 20 --grid-size 6 --objects 8 --humans 0 --max-steps 100
```

9) High human density, no objects

```
python "Lab-4/test_mod/random_move_sim.py" --trials 20 --grid-size 6 --objects 0 --humans 8 --max-steps 100
```

10) Humans nearly fill grid — checks placement feasibility

```
python "Lab-4/test_mod/random_move_sim.py" --trials 1 --grid-size 3 --objects 2 --humans 6 --max-steps 50
```

11) Many objects, long horizon

```
python "Lab-4/test_mod/random_move_sim.py" --trials 10 --grid-size 15 --objects 20 --humans 5 --max-steps 1000
```

12) Very small max steps to test early termination

```
python "Lab-4/test_mod/random_move_sim.py" --trials 5 --grid-size 10 --objects 5 --humans 5 --max-steps 1
```

13) Moderate run with verbose tracing for debugging

```
python "Lab-4/test_mod/random_move_sim.py" --trials 30 --grid-size 8 --objects 3 --humans 3 --max-steps 30 --verbose
```

14) Small grid, many trials to measure aggregates

```
python "Lab-4/test_mod/random_move_sim.py" --trials 100 --grid-size 4 --objects 3 --humans 1 --max-steps 100
```

15) Sparse objects on a large grid

```
python "Lab-4/test_mod/random_move_sim.py" --trials 10 --grid-size 50 --objects 1 --humans 1 --max-steps 1000
```

16) Heavy occupancy but feasible placements

```
python "Lab-4/test_mod/random_move_sim.py" --trials 3 --grid-size 7 --objects 6 --humans 6 --max-steps 500
```

17) Few steps, test collecting via random walk only

```
python "Lab-4/test_mod/random_move_sim.py" --trials 1 --grid-size 5 --objects 4 --humans 0 --max-steps 4
```

18) Balanced obstacles and goals

```
python "Lab-4/test_mod/random_move_sim.py" --trials 10 --grid-size 12 --objects 10 --humans 10 --max-steps 300
```

19) Few objects, many humans — stress A* obstacle cases

```
python "Lab-4/test_mod/random_move_sim.py" --trials 25 --grid-size 9 --objects 2 --humans 7 --max-steps 150
```

20) Near-full occupancy (feasible): nearly every cell has an object or human

```
python "Lab-4/test_mod/random_move_sim.py" --trials 1 --grid-size 10 --objects 49 --humans 50 --max-steps 1000
```

---

Notes:

- If a case is infeasible (objects + humans + 1 > grid_size*grid_size) the placement loops will not terminate; adjust counts accordingly.
- For reproducible runs, consider modifying `simulate()` to accept a `--seed` or set `random.seed(...)` before each trial.
