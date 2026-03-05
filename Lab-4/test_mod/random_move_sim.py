import random
import argparse
import heapq


def simulate(trials=100, grid_size=10, objects_count=5, humans_count=3, max_steps=100, verbose=False):
    random.seed()
    human_encounters = 0
    nearest_path_selected = 0
    objects_collected = 0

    for t in range(trials):
        # place robot in center
        robot = (grid_size // 2, grid_size // 2)

        # place unique objects and humans
        positions = set()
        positions.add(robot)

        objects = set()
        while len(objects) < objects_count:
            p = (random.randint(0, grid_size - 1), random.randint(0, grid_size - 1))
            if p not in positions:
                objects.add(p)
                positions.add(p)

        humans = set()
        while len(humans) < humans_count:
            p = (random.randint(0, grid_size - 1), random.randint(0, grid_size - 1))
            if p not in positions:
                humans.add(p)
                positions.add(p)

        steps = 0
        if verbose:
            print(f"--- Trial {t+1} start: robot={robot}, objects={sorted(objects)}, humans={sorted(humans)}")

        while steps < max_steps and objects:
            steps += 1
            # random move: up/down/left/right
            move = random.choice([(0, 1), (0, -1), (1, 0), (-1, 0)])
            new_robot = (max(0, min(grid_size - 1, robot[0] + move[0])),
                         max(0, min(grid_size - 1, robot[1] + move[1])))

            if verbose:
                print(f"Step {steps}: move {move} -> {new_robot}")

            robot = new_robot

            # encounter human
            if robot in humans:
                human_encounters += 1
                if verbose:
                    print(f"  encountered human at {robot}")

                # A* pathfinding to nearest object avoiding human cells
                def heuristic(a, b):
                    return abs(a[0] - b[0]) + abs(a[1] - b[1])

                def astar(start, goal, obstacles):
                    open_set = []
                    heapq.heappush(open_set, (0 + heuristic(start, goal), 0, start))
                    came_from = {}
                    g_score = {start: 0}

                    while open_set:
                        _, current_g, current = heapq.heappop(open_set)
                        if current == goal:
                            # reconstruct path
                            path = [current]
                            while current in came_from:
                                current = came_from[current]
                                path.append(current)
                            return list(reversed(path))

                        # neighbors: 4-dir
                        for dx, dy in ((0,1),(0,-1),(1,0),(-1,0)):
                            neighbor = (current[0] + dx, current[1] + dy)
                            # bounds
                            if not (0 <= neighbor[0] < grid_size and 0 <= neighbor[1] < grid_size):
                                continue
                            if neighbor in obstacles:
                                continue
                            tentative_g = current_g + 1
                            if tentative_g < g_score.get(neighbor, float('inf')):
                                came_from[neighbor] = current
                                g_score[neighbor] = tentative_g
                                f = tentative_g + heuristic(neighbor, goal)
                                heapq.heappush(open_set, (f, tentative_g, neighbor))
                    return None

                # find nearest object by A* path length
                best_path = None
                best_obj = None
                for o in objects:
                    path = astar(robot, o, humans)
                    if path:
                        if best_path is None or len(path) < len(best_path):
                            best_path = path
                            best_obj = o

                if best_path is None:
                    # fallback: choose nearest by Manhattan and do greedy move
                    def manhattan(a, b):
                        return abs(a[0] - b[0]) + abs(a[1] - b[1])

                    nearest = min(objects, key=lambda o: manhattan(robot, o))
                    if verbose:
                        print(f"  no A* path found; falling back to greedy towards {nearest}")
                    nearest_path_selected += 1
                    while robot != nearest and steps < max_steps:
                        steps += 1
                        dx = 0 if robot[0] == nearest[0] else (1 if nearest[0] > robot[0] else -1)
                        dy = 0 if robot[1] == nearest[1] else (1 if nearest[1] > robot[1] else -1)
                        if dx != 0:
                            robot = (robot[0] + dx, robot[1])
                        else:
                            robot = (robot[0], robot[1] + dy)
                        robot = (max(0, min(grid_size - 1, robot[0])), max(0, min(grid_size - 1, robot[1])))
                        if verbose:
                            print(f"  greedy Step {steps}: moved to {robot}")
                        if robot in humans:
                            human_encounters += 1
                            if verbose:
                                print(f"    hit another human at {robot}")
                        if robot in objects:
                            objects_collected += 1
                            objects.remove(robot)
                            if verbose:
                                print(f"    collected object at {robot}")
                            break
                else:
                    nearest_path_selected += 1
                    if verbose:
                        print(f"  selected object at {best_obj} via A* path of length {len(best_path)-1}")
                    # follow the A* path (skip the start node)
                    for node in best_path[1:]:
                        if steps >= max_steps:
                            break
                        steps += 1
                        robot = node
                        if verbose:
                            print(f"  A* Step {steps}: moved to {robot}")
                        if robot in humans:
                            human_encounters += 1
                            if verbose:
                                print(f"    unexpectedly hit human at {robot}")
                        if robot in objects:
                            objects_collected += 1
                            objects.remove(robot)
                            if verbose:
                                print(f"    collected object at {robot}")
                            break

            # collect object if landed on it during random walk
            if robot in objects:
                objects_collected += 1
                objects.remove(robot)
                if verbose:
                    print(f"  collected object at {robot}")

        if verbose:
            print(f"--- Trial {t+1} end: remaining objects={len(objects)}\n")

    print("Number of human encountered:", human_encounters)
    print("Number of nearest path selected and avoided:", nearest_path_selected)
    print("Number of object collected:", objects_collected)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Random robot movement simulation')
    parser.add_argument('--trials', type=int, default=100)
    parser.add_argument('--grid-size', type=int, default=10)
    parser.add_argument('--objects', type=int, default=5)
    parser.add_argument('--humans', type=int, default=3)
    parser.add_argument('--max-steps', type=int, default=100)
    parser.add_argument('--verbose', action='store_true')
    args = parser.parse_args()

    simulate(trials=args.trials, grid_size=args.grid_size, objects_count=args.objects,
             humans_count=args.humans, max_steps=args.max_steps, verbose=args.verbose)
