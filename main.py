"""Inventing a tiny holiday, with its celebration instructions."""

from os import environ, makedirs
from os.path import join

holiday_announcement = "National Leftover Day: celebrate by eating whatever's in the fridge, no questions asked."

# Keep the holiday announcement short enough for the bounty rules.
assert holiday_announcement.count("\n") == 0
assert len(holiday_announcement) <= 140

target_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
makedirs(target_dir, exist_ok=True)
with open(join(target_dir, "entry.txt"), "w", encoding="utf-8") as outfile:
    outfile.write(holiday_announcement)
