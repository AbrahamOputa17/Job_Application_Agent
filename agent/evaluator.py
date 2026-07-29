from agent.planner import Action


class Evaluator:

    def evaluate(self, action, state):
        action_name = action.value if isinstance(action, Action) else str(action)

        if action_name == "search_jobs":
            return getattr(state, "jobs_found", False) or len(getattr(state, "jobs", [])) > 0

        if action_name == "filter_jobs":
            return getattr(state, "jobs_filtered", False)

        if action_name == "match_jobs":
            return getattr(state, "jobs_ranked", False) or len(getattr(state, "ranked_jobs", [])) > 0

        if action_name == "optimize_resume":
            return getattr(state, "resume_ready", False) or bool(getattr(state, "resume_path", ""))

        if action_name == "generate_cover_letter":
            return getattr(state, "cover_letter_ready", False) or bool(getattr(state, "cover_letter_path", ""))

        if action_name == "apply":
            return getattr(state, "applications_submitted", 0) > 0

        return True