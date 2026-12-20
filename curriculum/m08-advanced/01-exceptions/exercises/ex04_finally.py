"""Exercise 4 · Cleanup with finally

`run_job(job, log)` must:

* append "start" to log
* call job() and return its result
* if job raises, append f"error: {err}" to log and re-raise the SAME exception
* ALWAYS append "end" to log (success or failure)

    log = []; run_job(lambda: 42, log) -> 42; log -> ["start", "end"]
"""


def run_job(job, log):
    # TODO
    pass
