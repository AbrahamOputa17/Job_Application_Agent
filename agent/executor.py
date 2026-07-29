from agent.planner import Action, Planner


def search_jobs(state):
    pass


def filter_jobs(state):
    pass


def rank_jobs(state):
    pass


def optimize_resume(state):
    pass


def generate_cover_letter(state):
    pass


def apply(state):
    pass


def save_results(state):
    pass


def notify(state):
    pass


class Executor:
    def __init__(self, planner: Planner | None = None):
        self.planner = planner or Planner()

    def execute(self, action_or_state, state=None):
        if state is None:
            state = action_or_state
            action = self.planner.plan(state)
        else:
            action = action_or_state

        if action == Action.SEARCH_JOBS:
            search_jobs(state)
            state.jobs_found = True
            state.completed_steps.append("search_jobs")
        elif action == Action.FILTER_JOBS:
            filter_jobs(state)
            state.jobs_filtered = True
            state.completed_steps.append("filter_jobs")
        elif action == Action.MATCH_JOBS:
            rank_jobs(state)
            state.jobs_ranked = True
            state.completed_steps.append("match_jobs")
        elif action == Action.OPTIMIZE_RESUME:
            optimize_resume(state)
            state.resume_ready = True
            state.completed_steps.append("optimize_resume")
        elif action == Action.GENERATE_COVER_LETTER:
            generate_cover_letter(state)
            state.cover_letter_ready = True
            state.completed_steps.append("generate_cover_letter")
        elif action == Action.APPLY:
            apply(state)
            state.applications_submitted += 1
            state.completed_steps.append("apply")
        elif action == Action.SAVE:
            save_results(state)
            state.saved = True
            state.completed_steps.append("save")
        elif action == Action.NOTIFY:
            notify(state)
            state.notified = True
            state.completed_steps.append("notify")
        elif action == Action.FINISH:
            state.finished = True
            state.completed_steps.append("finish")

        return action
