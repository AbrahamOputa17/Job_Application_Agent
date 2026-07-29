class JobRanker:

    def rank(
        self,
        jobs,
        matcher,
        profile,
    ):

        ranked = []

        for job in jobs:

            score = matcher.match(
                profile,
                job,
            )

            ranked.append(
                {
                    "score": score,
                    "job": job,
                }
            )

        ranked.sort(
            key=lambda x: x["score"],
            reverse=True,
        )

        return ranked