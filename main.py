import os
import sys

LINE = "1 star. Great views, lethal amenities: the sun burns you, the sea drowns you, bugs eat you free, and checkout is a rocket."


def main() -> int:
    if not LINE.strip() or len(LINE) > 159 or "\n" in LINE or "\r" in LINE:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
