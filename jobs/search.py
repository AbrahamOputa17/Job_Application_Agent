from providers.jsearch import JSearchProvider
from providers.adzuna import AdzunaProvider
from providers.jooble import JoobleProvider

from jobs.deduplicator import remove_duplicates
from jobs.normalizer import normalize_jobs
from jobs.cache import create_cache_key, get_cached_jobs, cache_jobs


class JobSearch:

    def __init__(self):
        self.providers = [
            JSearchProvider(),
            AdzunaProvider(),
            JoobleProvider(),
        ]

    async def search(
        self,
        query: str,
        location: str,
        remote: bool = False,
    ):
        # Check cache first
        cache_key = create_cache_key(query, location, remote)
        cached = get_cached_jobs(cache_key)
        if cached is not None:
            return cached

        jobs = []

        for provider in self.providers:
            try:
                results = await provider.search(
                    query=query,
                    location=location,
                    remote=remote,
                )
                jobs.extend(results)
            except Exception:
                # One failing provider should not block the others
                continue

        jobs = normalize_jobs(jobs)
        jobs = remove_duplicates(jobs)

        cache_jobs(cache_key, jobs)

        return jobs