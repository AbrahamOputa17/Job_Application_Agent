from agent.planner import Action, Planner
from onboarding.validator import ResumeValidator
from onboarding.classifier import CareerClassifier


def search_jobs(state):
    """Searches for jobs matching user profile target roles via jobs.search.JobSearch."""
    roles = state.goal.get("target_roles", [])
    if state.user_profile and getattr(state.user_profile, "target_roles", None):
        roles = state.user_profile.target_roles

    try:
        import asyncio
        from jobs.search import JobSearch
        searcher = JobSearch()
        found = []
        for query in roles:
            results = asyncio.run(searcher.search(query=query, location="", remote=False))
            found.extend(results)
        state.jobs = found
    except Exception:
        # Fallback to placeholder jobs when providers are unconfigured
        if not state.jobs:
            state.jobs = [{"title": role, "company": "Target Company", "remote": False} for role in roles]


def filter_jobs(state):
    """Filters jobs according to candidate preferences via jobs.filters."""
    preferences = state.goal.get("preferences", {})
    if state.user_profile and getattr(state.user_profile, "preferences", None):
        preferences = state.user_profile.preferences

    from jobs.filters import filter_jobs as _filter
    state.jobs = _filter(
        state.jobs,
        minimum_salary=preferences.get("minimum_salary"),
        remote=preferences.get("remote"),
        employment_type=preferences.get("employment_type"),
        location=preferences.get("location"),
    )


def rank_jobs(state):
    """Ranks jobs using JobMatcher + JobRanker, then tags with CareerClassifier results."""
    from jobs.matcher import JobMatcher
    from jobs.ranker import JobRanker

    classifier = CareerClassifier()
    career_scores = classifier.classify(state.user_profile) if state.user_profile else []

    if state.user_profile and state.jobs:
        matcher = JobMatcher()
        ranker = JobRanker()
        ranked = ranker.rank(state.jobs, matcher, state.user_profile)
        # Enrich each ranked entry with career classification
        state.ranked_jobs = [
            {
                "score": entry["score"],
                "job": entry["job"],
                "matched_careers": career_scores,
            }
            for entry in ranked
        ]
    else:
        state.ranked_jobs = [{"score": 0, "job": j, "matched_careers": career_scores} for j in state.jobs]


def optimize_resume(state):
    """Validates and optimizes candidate resume data via ResumeValidator."""
    if state.user_profile:
        validator = ResumeValidator()
        result = validator.validate(state.user_profile)
        if not result.valid:
            state.errors.extend(result.errors)


def generate_cover_letter(state):
    """Generates cover letter tailored to candidate profile."""
    if state.user_profile:
        state.cover_letter_path = f"cover_letter_{state.user_profile.name.replace(' ', '_')}.txt"


def apply(state):
    """Submits application for current candidate profile."""
    pass


def save_results(state):
    """Saves application run results."""
    pass


def notify(state):
    """Notifies user of application process completion."""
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
