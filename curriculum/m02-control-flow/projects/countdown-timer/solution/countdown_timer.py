"""Countdown timer: reference solution."""

import time


def format_time(seconds):
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours:02}:{minutes:02}:{secs:02}"


def countdown(seconds, sleep=time.sleep):
    for s in range(seconds, 0, -1):
        print(format_time(s))
        sleep(1)
    print("TIME'S UP!")


def main():
    countdown(int(input("Seconds: ")))


if __name__ == "__main__":
    main()
