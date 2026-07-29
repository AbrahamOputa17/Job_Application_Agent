import uuid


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

            name=resume.name,

            target_roles=careers,

            resume_path=resume_path,

            cover_letter_path="",

            skills=resume.skills,

            projects=resume.projects,

            experience=resume.experience,

            education=resume.education,

            certifications=resume.certifications,

            preferences=preferences
        )