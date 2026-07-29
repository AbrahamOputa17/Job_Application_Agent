from dataclasses import dataclass, field
from typing import List


@dataclass
class ValidationResult:
    valid: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)


class ResumeValidator:

    def validate(self, resume):

        errors = []

        warnings = []

        name = getattr(resume, "name", None)
        if not name:
            errors.append("Missing name.")

        email = getattr(resume, "email", None)
        if not email:
            errors.append("Missing email.")

        skills = getattr(resume, "skills", None) or []
        if len(skills) == 0:
            errors.append("No skills detected.")

        experience = getattr(resume, "experience", None) or []
        if len(experience) == 0:
            warnings.append(
                "No work experience detected."
            )

        return ValidationResult(

            valid=len(errors) == 0,

            errors=errors,

            warnings=warnings
        )