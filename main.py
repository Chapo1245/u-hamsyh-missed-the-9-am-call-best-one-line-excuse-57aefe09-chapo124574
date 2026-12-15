"""Write the one-line excuse for the missed 9 AM call to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry — took the trash out at 8:57 in socks, door clicked shut, "
    "so I waved at your 9 AM call through the glass."
)


def main() -> None:
    # Gate: UTF-8 text, 1-120 characters, a single line, not only whitespace.
    assert 1 <= len(EXCUSE) <= 120
    assert "\n" not in EXCUSE and EXCUSE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
