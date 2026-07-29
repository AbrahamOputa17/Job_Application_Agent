class CareerClassifier:

    CAREERS = {

        "AI Engineer": [
            "LangChain",
            "OpenAI",
            "RAG",
            "LLM",
            "Prompt Engineering"
        ],

        "Backend Engineer": [
            "FastAPI",
            "Flask",
            "Redis",
            "Docker",
            "REST"
        ],

        "Data Analyst": [
            "Power BI",
            "Excel",
            "SQL",
            "Tableau"
        ]
    }

    def classify(self, resume):

        scores = {}

        resume_skills = getattr(resume, "skills", []) or []

        user_skills_lower = {s.lower() for s in resume_skills if isinstance(s, str)}

        for career, keywords in self.CAREERS.items():

            score = 0

            for keyword in keywords:

                if keyword.lower() in user_skills_lower:

                    score += 1

            scores[career] = score

        return sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )