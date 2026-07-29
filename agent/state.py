from dataclasses import dataclass, field
from typing import List, Dict, Optional
from onboarding.profile_builder import UserProfile


@dataclass
class AgentState:

    user_profile: Optional[UserProfile] = None

    goal: Dict = field(default_factory=dict)

    jobs: List[Dict] = field(default_factory=list)

    ranked_jobs: List[Dict] = field(default_factory=list)

    current_job: Optional[Dict] = None

    resume_path: str = ""

    cover_letter_path: str = ""

    applications_submitted: int = 0

    max_applications: int = 20

    errors: List[str] = field(default_factory=list)

    completed_steps: List[str] = field(default_factory=list)

    finished: bool = False

    jobs_found: bool = False

    jobs_filtered: bool = False

    jobs_ranked: bool = False

    resume_ready: bool = False

    cover_letter_ready: bool = False

    saved: bool = False

    notified: bool = False

    @classmethod
    def from_profile(cls, profile: UserProfile, max_applications: int = 20) -> "AgentState":
        """
        Creates an AgentState initialized with candidate data from onboarding UserProfile.
        """
        return cls(
            user_profile=profile,
            resume_path=getattr(profile, "resume_path", ""),
            cover_letter_path=getattr(profile, "cover_letter_path", ""),
            goal={
                "target_roles": getattr(profile, "target_roles", []),
                "skills": getattr(profile, "skills", []),
                "preferences": getattr(profile, "preferences", {})
            },
            max_applications=max_applications
        )
