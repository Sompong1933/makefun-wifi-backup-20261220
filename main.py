#!/usr/bin/env python3
"""Write one funny backup-plan sentence for a total Wi-Fi outage."""

import os

OPENING = "When the Wi-Fi dies, I crown the router with a colander"
MIDDLE = "teach the goldfish Morse code"
ENDING = "let it tap my emails against the glass until the internet apologizes and crawls back"


def build_sentence() -> str:
    line = f"{OPENING}, {MIDDLE}, and {ENDING}."
    assert "\n" not in line
    assert line.count(".") == 1 and line.endswith(".")
    assert "http" not in line and "@" not in line
    assert 1 <= len(line) <= 240, len(line)
    return line


def main() -> None:
    line = build_sentence()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
