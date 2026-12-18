"""One-line excuse entry: writes the final line to /output/entry.txt."""

import os

LINE = (
    "Traffic was fine. I spent 41 minutes rehearsing this excuse "
    "in the shower, so the excuse caused the delay it explains."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
