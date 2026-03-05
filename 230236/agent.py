import random

class Agent:
    def __init__(self, env):
        self.env = env
        self.x = env.rows // 2
        self.y = env.cols // 2
        while not env.is_free(self.x, self.y):
            self.x = random.randint(0, env.rows-1)
            self.y = random.randint(0, env.cols-1)

        self.collected = 0
        self.visited = set()
        self.visited.add((self.x, self.y))
        self.steps = []
        self.total_moves = 0

    def possible_moves(self):
        moves = [(-1,0,"UP"), (1,0,"DOWN"), (0,-1,"LEFT"), (0,1,"RIGHT")]
        valid_moves = []
        for dx, dy, action in moves:
            nx, ny = self.x+dx, self.y+dy
            if self.env.is_free(nx, ny) and (nx,ny) not in self.visited:
                valid_moves.append((nx, ny, action))
        return valid_moves

    def act(self):
        if self.env.has_object(self.x, self.y):
            self.env.collect_object(self.x, self.y)
            self.collected += 1
            self.steps.append(f"({self.x},{self.y}) -> COLLECTED OBJECT")

        moves = self.possible_moves()
        if not moves:
            self.steps.append(f"({self.x},{self.y}) -> STUCK, no unvisited moves")
            return False

        nx, ny, action = random.choice(moves)
        self.steps.append(f"({self.x},{self.y}) -> MOVE {action} to ({nx},{ny})")
        self.x, self.y = nx, ny
        self.visited.add((self.x, self.y))
        self.total_moves += 1
        return True

    def at_edge(self):
        return self.x == 0 or self.y == 0 or self.x == self.env.rows-1 or self.y == self.env.cols-1
