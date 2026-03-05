# Project Specification: Random Move Robot Simulation

## Problem Statement

Simulate a mobile robot operating in a discrete 2D grid environment. The robot selects actions according to simple policies (e.g., random move) and interacts with an environment that may include obstacles. The goals are:
- Validate robot and environment modules.
- Produce deterministic test cases for core scenarios.
- Measure performance metrics such as distance traveled, collisions, and time steps.

This repository contains policy and system modules used to run these simulations (see linked files below).

## Key Files (implementation references)

- [Lab-4(220216)/sys_module/environment.py](Lab-4(220216)/sys_module/environment.py#L1)
- [Lab-4(220216)/policy_module/policy.py](Lab-4(220216)/policy_module/policy.py#L1)
- [Lab-4(220216)/test_mod/random_move_sim.py](Lab-4(220216)/test_mod/random_move_sim.py#L1)

## Data Structures

Below are the primary data structures used across the simulation and tests (Python-like descriptions):

- `Grid`
  - `width: int`
  - `height: int`
  - `cells: List[List[Cell]]`  # occupancy, obstacles

- `Cell`
  - `is_obstacle: bool`

- `RobotState`
  - `x: int`
  - `y: int`
  - `orientation: str`  # e.g., 'N','S','E','W' (optional)

- `Action` (enum)
  - `MOVE_NORTH`, `MOVE_SOUTH`, `MOVE_EAST`, `MOVE_WEST`, `STAY`

- `Observation`
  - `nearby_cells: Dict[str, bool]`  # obstacle presence keyed by direction

- `TestCase` (input spec)
  - `id: str`
  - `grid_width: int`
  - `grid_height: int`
  - `obstacles: List[Tuple[int,int]]`
  - `initial_state: RobotState`
  - `policy: str`  # e.g., "random"
  - `max_steps: int`

- `PerformanceMetrics`
  - `steps_taken: int`
  - `distance_traveled: int`
  - `collisions: int`
  - `final_position: Tuple[int,int]`

## Input Test Cases (examples)

Example inputs are presented as JSON-like objects. These should map to the `TestCase` structure above.

1) Basic empty 5x5 grid, random moves

```json
{
  "id": "basic-empty-5x5",
  "grid_width": 5,
  "grid_height": 5,
  "obstacles": [],
  "initial_state": {"x": 2, "y": 2},
  "policy": "random",
  "max_steps": 10
}
```

2) Obstacle collision test

```json
{
  "id": "obstacle-collision",
  "grid_width": 5,
  "grid_height": 5,
  "obstacles": [[2,3],[3,2]],
  "initial_state": {"x": 2, "y": 2},
  "policy": "random",
  "max_steps": 20
}
```

3) Performance / large grid stress test

```json
{
  "id": "large-50x50",
  "grid_width": 50,
  "grid_height": 50,
  "obstacles": [],
  "initial_state": {"x": 25, "y": 25},
  "policy": "random",
  "max_steps": 1000
}
```

Notes: use a fixed PRNG seed in tests for deterministic reproducibility when policies are randomized.

## Expected Output Test Cases (example expectations)

For each input `TestCase`, the test harness should verify a small set of properties rather than exact trajectories (unless PRNG is fixed):

- `trajectory`: List of positions visited (optional exact match when deterministic).
- `final_position`: The robot's final (x,y) coordinates.
- `steps_taken`: Number of steps executed (<= `max_steps`).
- `collisions`: Number of attempted moves into obstacles (should be 0 in obstacle-free tests).
- `distance_traveled`: Manhattan distance sum of executed moves.

Example expected outputs for `basic-empty-5x5` (when deterministic seed is set):

```json
{
  "id": "basic-empty-5x5",
  "final_position": [3,1],
  "steps_taken": 10,
  "collisions": 0,
  "distance_traveled": 9
}
```

If randomness is not fixed, assert invariants instead of exact values, e.g.:
- `0 <= collisions <= max_steps`
- `0 <= distance_traveled <= max_steps`
- `final_position` inside grid bounds

## Test Harness / Running

- Unit tests and small simulators live under `Lab-4(220216)/test_mod/`.
- To run the random-move simulation directly for a test case, execute the test module for that sim; e.g., run [Lab-4(220216)/test_mod/random_move_sim.py](Lab-4(230236)/test_mod/random_move_sim.py#L1) with a fixed seed.

Example (python):

```powershell
python Lab-4(230236)/test_mod/random_move_sim.py --case basic-empty-5x5 --seed 42
```

## Notes & Recommendations

- Add a small JSON/YAML test-case loader that maps the `TestCase` structure to the simulator API.
- Keep random seeds in test fixtures to allow exact output matching when needed.
- Record run logs (trajectory + metrics) to a per-test output file for easy inspection.

---

Last updated: 2026-02-24
