from agent.planner import Planner
from agent.executor import Executor


class Workflow:

    def __init__(self):

        self.planner = Planner()
        self.executor = Executor()

    def run(self, state):

        while not state.finished:

            action = self.planner.plan(state)

            self.executor.execute(action, state)