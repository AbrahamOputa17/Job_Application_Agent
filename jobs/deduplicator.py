from typing import List, Dict
import hashlib


def generate_job_key(job: Dict) -> str:
    """
    Generate a unique fingerprint for a job.
    """

    title = (job.get("title") or "").strip().lower()
    company = (job.get("company") or "").strip().lower()
    location = (job.get("location") or "").strip().lower()

    fingerprint = f"{title}:{company}:{location}"

    return hashlib.md5(fingerprint.encode()).hexdigest()


def remove_duplicates(jobs: List[Dict]) -> List[Dict]:
    """
    Remove duplicate job listings.
    """

    seen = set()
    unique_jobs = []

    for job in jobs:

        key = generate_job_key(job)

        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)

    return unique_jobs