from enum import Enum


class Action(Enum):
    SEARCH_JOBS = "search_jobs"
    FILTER_JOBS = "filter_jobs"
    MATCH_JOBS = "match_jobs"
    OPTIMIZE_RESUME = "optimize_resume"
    GENERATE_COVER_LETTER = "generate_cover_letter"
    APPLY = "apply"
    SAVE = "save"
    NOTIFY = "notify"
    FINISH = "finish"


class Planner:

    def plan(self, state):

        if not state.jobs_found:
            return Action.SEARCH_JOBS

        if not state.jobs_filtered:
            return Action.FILTER_JOBS

        if not state.jobs_ranked:
            return Action.MATCH_JOBS

        if not state.resume_ready:
            return Action.OPTIMIZE_RESUME

        if not state.cover_letter_ready:
            return Action.GENERATE_COVER_LETTER

        if not state.applications_submitted:
            return Action.APPLY

        if not state.saved:
            return Action.SAVE

        if not state.notified:
            return Action.NOTIFY

        return Action.FINISH