import os
import sys

LINE = "1 star. Great views, lethal amenities: the sun burns you, the sea drowns you, bugs eat you free, and checkout is a rocket."


def main() -> int:
    # Gate: one UTF-8 line of 1-159 characters, not only whitespace.
    if not LINE.strip() or len(LINE) > 159:
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in LINE):
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
