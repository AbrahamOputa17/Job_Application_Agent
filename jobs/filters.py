def filter_jobs(
    jobs,
    *,
    minimum_salary=None,
    remote=None,
    employment_type=None,
    location=None,
):

    filtered = jobs

    if minimum_salary is not None:
        filtered = [
            job
            for job in filtered
            if (job.get("salary") or 0) >= minimum_salary
        ]

    if remote is not None:
        filtered = [
            job
            for job in filtered
            if job.get("remote") == remote
        ]

    if employment_type:
        filtered = [
            job
            for job in filtered
            if job.get("employment_type") == employment_type
        ]

    if location:
        loc = location.lower()
        filtered = [
            job
            for job in filtered
            if loc in (job.get("location") or "").lower()
        ]

    return filtered