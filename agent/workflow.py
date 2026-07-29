from agent.planner import Planner
from agent.executor import Executor
from agent.state import AgentState
from onboarding.profile_builder import UserProfile


class Workflow:

    def __init__(self):

        self.planner = Planner()
        self.executor = Executor(planner=self.planner)

    def run(self, state: AgentState):

        while not state.finished:

            action = self.planner.plan(state)

            self.executor.execute(action, state)

        return state

    def run_for_profile(self, profile: UserProfile, max_applications: int = 20) -> AgentState:
        """
        Convenience entry point that creates an AgentState from an onboarding UserProfile
        and executes the complete application workflow.
        """
        state = AgentState.from_profile(profile, max_applications=max_applications)
        return self.run(state)