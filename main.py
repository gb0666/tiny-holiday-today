"""Name a Tiny Holiday for Today - one tiny holiday, 140 chars max."""

import os

# No cooking, no shopping, no questions. Just open the fridge and celebrate.
ENTRY = "National Leftover Day: celebrate by eating whatever's in the fridge, no questions asked."


def write_entry():
    # One line only, and it must fit the bounty's limit.
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
