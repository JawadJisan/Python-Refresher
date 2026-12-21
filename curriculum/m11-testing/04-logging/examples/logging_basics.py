"""Levels, named loggers, lazy arguments, tracebacks and extra fields."""

import logging
import sys

# Configure ONCE, at startup. stdout so the playground shows it next to prints.
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)-8s %(name)s: %(message)s",
    stream=sys.stdout,
)

logger = logging.getLogger("shop.orders")

logger.debug("hidden: the level is INFO")
logger.info("order %s placed by %s", 1042, "ada")
logger.warning("stock low for %s (%d left)", "kiwi", 2)

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("could not split the bill")     # ERROR + traceback

logging.getLogger("shop.orders").setLevel(logging.DEBUG)   # turn ONE module up
logger.debug("now visible")
logging.getLogger("shop.payments").debug("still hidden: other loggers stay at INFO")
