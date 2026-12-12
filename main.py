#!/usr/bin/env python3
"""Write one Wi-Fi excuse line to /output/entry.txt."""

import os

# Router's own voice: three concrete overloads escalate to the amber
# light, then the flat confession that fainting is its only mute button.
LINE = (
    "I dropped you because 47 devices, your neighbour's fridge ordering "
    "milk, and a vacuum updating firmware at 2:47 a.m. turned my amber "
    "light solid panic, so I fainted: my only mute button."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
