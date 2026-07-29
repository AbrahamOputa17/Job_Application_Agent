from dataclasses import dataclass, field
from typing import List, Dict, Any
import uuid


@dataclass
class UserProfile:
    id: str
    name: str
    target_roles: List[str]
    resume_path: str
    cover_letter_path: str = ""
    skills: List[str] = field(default_factory=list)
    projects: List[Any] = field(default_factory=list)
    experience: List[Any] = field(default_factory=list)
    education: List[Any] = field(default_factory=list)
    certifications: List[Any] = field(default_factory=list)
    preferences: Dict[str, Any] = field(default_factory=dict)


class ProfileBuilder:

    def build(

        self,

        resume,

        careers,

        preferences,

        resume_path

    ):

        return UserProfile(

            id=str(uuid.uuid4()),

            name=getattr(resume, "name", ""),

            target_roles=careers,

            resume_path=resume_path,

            cover_letter_path="",

            skills=getattr(resume, "skills", []),

            projects=getattr(resume, "projects", []),

            experience=getattr(resume, "experience", []),

            education=getattr(resume, "education", []),

            certifications=getattr(resume, "certifications", []),

            preferences=preferences

        )