class ResumeValidator:

    def validate(self, resume):

        errors = []

        warnings = []

        if not resume.name:
            errors.append("Missing name.")

        if not resume.email:
            errors.append("Missing email.")

        if len(resume.skills) == 0:
            errors.append("No skills detected.")

        if len(resume.experience) == 0:
            warnings.append(
                "No work experience detected."
            )

        return ValidationResult(

            valid=len(errors) == 0,

            errors=errors,

            warnings=warnings
        )