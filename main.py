"""Write the cold brew concentrate formula to /output/entry.txt."""

import os

ENTRY = (
    "100g coarse coffee (sea-salt grind) + 800g room-temp water (1:8) "
    "+ 1g salt; stir, steep 16h covered, paper-strain, dilute 1:1 "
    "with water over ice. Salt cuts bitterness."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
