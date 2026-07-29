from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class AgentState:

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