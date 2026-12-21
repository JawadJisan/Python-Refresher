"""Exercise 1 · The right level for each message

Create a module-level `logger = logging.getLogger(__name__)` and use it in
`process_order(order_id, quantity)`:

  - always:              INFO     "processing order %s"          (order_id)
  - quantity > 100:      WARNING  "large order %s: %d items"     (order_id, quantity)
  - quantity <= 0:       ERROR    "invalid quantity %d for order %s" (quantity, order_id)
                         and return False (no other messages after it)
  - otherwise return True

Pass the values as arguments (logger.info("... %s", order_id)), not as an
f-string; the test checks the message template.
"""

import logging


def process_order(order_id, quantity):
    # TODO
    pass
