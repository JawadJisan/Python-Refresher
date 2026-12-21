"""Alarm clock: see SPEC.md for the details."""

import time as clock_time
from datetime import datetime, time, timedelta


def parse_alarm(text):
    # TODO: "7:30" -> time(7, 30), invalid -> None
    pass


def next_alarm(now, alarm):
    # TODO: today if still ahead, else tomorrow
    pass


def format_remaining(delta):
    # TODO: "HH:MM:SS"
    pass


def run_alarm(target, clock=datetime.now, sleep=clock_time.sleep):
    # TODO: count down with clock() and sleep(1), then ring
    pass


def main(clock=datetime.now, sleep=clock_time.sleep):
    # TODO
    pass


if __name__ == "__main__":
    main()
