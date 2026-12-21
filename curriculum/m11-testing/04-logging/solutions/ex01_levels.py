"""Exercise 1 · The right level for each message"""

import logging

logger = logging.getLogger(__name__)


def process_order(order_id, quantity):
    logger.info("processing order %s", order_id)
    if quantity <= 0:
        logger.error("invalid quantity %d for order %s", quantity, order_id)
        return False
    if quantity > 100:
        logger.warning("large order %s: %d items", order_id, quantity)
    return True
