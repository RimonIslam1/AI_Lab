class Simulator:
    def __init__(self, env, agent):
        self.env = env
        self.agent = agent

    def run(self):
        total_objects = self.env.total_objects()

        while not self.agent.at_edge() and self.agent.total_moves < 100:
            if not self.agent.act():
                break

        collected = self.agent.collected
        performance = (collected / total_objects * 100) if total_objects > 0 else 0

        return self.agent.steps, collected, total_objects, performance, self.agent.total_moves