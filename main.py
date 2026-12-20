"""Writes the alarm clock's fifth-snooze text entry."""

import os

TEXT = (
    "Fifth snooze. The blanket has won 5-0, the floor is still cold, "
    "and your 9 a.m. meeting just started its warm-up without you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
