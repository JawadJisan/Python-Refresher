"""Exercise 3 · All settled"""

from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch_settled(urls, fetch, workers=8):
    results, errors = {}, {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(fetch, url): url for url in urls}
        for future in as_completed(futures):
            url = futures[future]
            try:
                results[url] = future.result()
            except Exception as err:
                errors[url] = f"{type(err).__name__}: {err}"
    return results, errors
