"""Exercise 4 · Cleanup with finally"""


def run_job(job, log):
    log.append("start")
    try:
        return job()
    except Exception as err:
        log.append(f"error: {err}")
        raise
    finally:
        log.append("end")
