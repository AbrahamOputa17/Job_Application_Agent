def normalize_job(job):

    return {
        "id": job.get("id"),

        "title": (
            job.get("job_title")
            or job.get("title")
        ),

        "company": (
            job.get("employer_name")
            or job.get("company", {}).get("display_name")
        ),

        "location": (
            job.get("job_city")
            or job.get("location", {}).get("display_name")
        ),

        "salary": (
            job.get("salary")
            or job.get("salary_max")
        ),

        "description": (
            job.get("job_description")
            or job.get("description")
        ),

        "apply_url": (
            job.get("job_apply_link")
            or job.get("redirect_url")
        ),

        "remote": job.get("remote", False),

        "provider": job.get("provider"),
    }


def normalize_jobs(jobs):

    return [
        normalize_job(job)
        for job in jobs
    ]