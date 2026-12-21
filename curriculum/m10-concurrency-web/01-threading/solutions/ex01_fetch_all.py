"""Exercise 1 · Fetch everything at once"""

from concurrent.futures import ThreadPoolExecutor


def fetch_all(urls, fetch, workers=8):
    with ThreadPoolExecutor(max_workers=workers) as pool:
        return dict(zip(urls, pool.map(fetch, urls), strict=True))
