#!/usr/bin/env python3
"""3-Minute Barista Cold Brew Concentrate Formula entry."""
import os

ENTRY = (
    "100g coarse coffee + 800g cold water in jar, stir 30s, steep 16h "
    "room temp, filter, dilute 1:1 over ice. Secret: never squeeze "
    "grounds \u2014 squeezing pulls bitterness."
)


def main():
    # Brief cap: at most 180 characters, all required elements present.
    assert len(ENTRY) <= 180, len(ENTRY)
    for token in ("100g", "800g", "coarse", "16h", "1:1", "Secret"):
        assert token in ENTRY, token
    out_dir = "/output" if os.path.isdir("/output") else "."
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
