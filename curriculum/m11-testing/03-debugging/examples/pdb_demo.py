"""Run locally with --debug to stop in pdb:  uv run python pdb_demo.py --debug

At the (Pdb) prompt try:  p numbers   n   p running   c
"""

import sys


def running_totals(numbers):
    totals = []
    running = 0
    for n in numbers:
        if "--debug" in sys.argv:
            breakpoint()                   # stops here on every loop
        running += n
        totals.append(running)
    return totals


print(running_totals([3, 1, 4]))
