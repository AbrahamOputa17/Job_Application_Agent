from cachetools import TTLCache

# Stores up to 1000 searches for 10 minutes
job_cache = TTLCache(maxsize=1000, ttl=600)


def get_cached_jobs(key: str):
    return job_cache.get(key)


def cache_jobs(key: str, jobs):
    job_cache[key] = jobs


def create_cache_key(
    query: str,
    location: str,
    remote: bool,
):
    return f"{query}:{location}:{remote}"