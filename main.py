"""Router excuse at 99 percent: bureaucratic policy, reboot, form that needs the download itself."""

import os

TEXT = '99% delivered; per department policy the final 1% requires a reboot, two blinking lights, and a form you can only download online.'
# gate: router voice at 99%, no stock bill/microwave/sorry, paradox punch at end; verified locally 130/180


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
