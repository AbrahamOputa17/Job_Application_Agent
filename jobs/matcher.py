class JobMatcher:

    def match(
        self,
        profile,
        job,
    ):
        """
        Score a job against a UserProfile from onboarding.
        Both profile (UserProfile dataclass) and job (normalized dict) are supported.
        """
        score = 0

        # --- Skills match ---
        profile_skills = {s.lower() for s in (getattr(profile, "skills", []) or [])}
        required_skills = [
            s.lower() for s in (job.get("required_skills") or [])
        ]
        if required_skills:
            matched = profile_skills & set(required_skills)
            score += len(matched) * 10

        # --- Location match ---
        preferences = getattr(profile, "preferences", {}) or {}
        preferred_location = (preferences.get("location") or "").lower()
        job_location = (job.get("location") or "").lower()
        if preferred_location and preferred_location in job_location:
            score += 15

        # --- Remote match ---
        wants_remote = preferences.get("remote", False)
        job_remote = job.get("remote", False)
        if wants_remote and job_remote:
            score += 15

        # --- Experience match ---
        min_experience = job.get("minimum_experience") or 0
        years_experience = preferences.get("years_experience") or len(
            getattr(profile, "experience", []) or []
        )
        if years_experience >= min_experience:
            score += 20

        # --- Education / Degree match ---
        accepted_degrees = [d.lower() for d in (job.get("accepted_degrees") or [])]
        user_education = getattr(profile, "education", []) or []
        if accepted_degrees and user_education:
            user_degrees = {
                (getattr(e, "degree", "") or "").lower()
                for e in user_education
            }
            if user_degrees & set(accepted_degrees):
                score += 10

        return score