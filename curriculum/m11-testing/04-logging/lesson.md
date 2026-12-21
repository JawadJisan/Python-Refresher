---
title: Logging
summary: "`print` is for users; `logging` is for you and production. Levels, `getLogger(__name__)`, lazy `%s` arguments, `logger.exception`, configuring once at startup, JSON logs, and checking logs in tests with `caplog`."
runtime: browser
requires: [functions/args-kwargs, advanced/exceptions, concurrency-web/env-vars, testing/fixtures-and-mocking]
map_example: examples/logging_basics.py
---

## The idea

`print` writes to stdout and that's all. A log record knows **when**, **how serious**, **which module** and (optionally) **which exception**. Where it goes, and how much of it, is decided in one place, at startup, without touching the code that logs.

```python
import logging

logger = logging.getLogger(__name__)      # one per module, named after it

def charge(order_id, amount):
    logger.info("charging order %s: %.2f", order_id, amount)
    if amount > 1_000:
        logger.warning("large charge on order %s", order_id)
```

- **Levels**, lowest to highest: `DEBUG` (details while developing), `INFO` (normal events), `WARNING` (odd but handled), `ERROR` (something failed), `CRITICAL` (the app can't continue). A logger set to `INFO` drops `DEBUG` records.
- **`getLogger(__name__)`** names loggers after modules (`shop.payments`), so you can turn one module up to DEBUG without drowning in the rest.
- **Pass arguments, don't pre-format.** `logger.debug("user %s", user)` only builds the string if the record will actually be shown. `logger.debug(f"user {user}")` always builds it, and log tools can't group messages that differ only in their values.
- **`logger.exception("msg")` inside an `except`** logs at ERROR *with the full traceback*. That's the line you want in production when something breaks.
- **Configure once, at startup** (in `main()`, never on import): `logging.basicConfig(level=..., format=...)`. Libraries only *create* loggers; the application decides what's shown. Read the level from an env var (`LOG_LEVEL`, M10) so you can turn on DEBUG without a code change.
- **Handlers and formatters** decide where records go (stderr, a file, a log service) and what they look like. Servers usually log **one JSON object per line**, so tools can filter by field. A small `logging.Formatter` subclass does it (exercise 4). `extra={"request_id": rid}` attaches fields to a record.
- **In tests, `caplog`** captures records: `caplog.records`, `caplog.messages`, and `caplog.set_level(logging.DEBUG)`.

## JS → Python

| JS / TS | Python |
|---|---|
| `console.log` / `console.error` | `logger.info` / `logger.error` |
| `pino()` / `winston.createLogger()` | `logging.getLogger(__name__)` |
| `logger.child({ module: "pay" })` | a logger named `"shop.pay"` (dotted names form a tree) |
| `level: process.env.LOG_LEVEL` | `logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"))` |
| `logger.info({ reqId }, "msg")` | `logger.info("msg", extra={"request_id": rid})` |
| `logger.error(err)` | `logger.exception("msg")` inside `except` |

## Examples

[▶ examples/logging_basics.py](examples/logging_basics.py)

## Common mistakes

- **Calling `basicConfig` in a library module or more than once.** Only the first call does anything (unless `force=True`), and libraries shouldn't decide the app's logging.
- **Adding a handler every time a setup function runs.** Every message then prints twice, three times... Check `logger.handlers` or configure once.
- **`logger.error(e)` instead of `logger.exception(...)`.** You lose the traceback, the most useful part.
- **f-strings in log calls.** They're built even when the level is off, and they defeat log grouping. Use `%s` arguments.
- **Logging secrets.** API keys, passwords and tokens end up in log storage that many people can read. Log an id, not the key.
- **Leaving `print` debugging in server code.** It has no level, no timestamp and can't be switched off.

## Teach it

- Replace the `print`s in an earlier project (the weather CLI) with logging, run it at INFO, then at `LOG_LEVEL=DEBUG`. No code changes between runs.
- Show the duplicate-handler bug: call a naive `setup()` twice and watch every line print twice.
- Log an exception with `logger.error(e)` and with `logger.exception(...)`. Ask which one they'd want at 3 a.m.
