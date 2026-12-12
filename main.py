"""Write one Yelp-style review, spoken by the packet itself.

The joke is built like a tiny scene: a star rating that sounds generous
until the details arrive, then a closing reason that is less about hunger
than about being the only company awake at that hour.
"""

import os

LINE = (
    "★★★★☆ I was boiled at 2:09 a.m.—third packet this week, "
    "Tuesday's unwashed mug, 9 a.m. deadline glowing. He keeps "
    "choosing me because I'm the only one awake who never asks "
    "if he's okay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
