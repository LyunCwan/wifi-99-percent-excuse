"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse: one line.

Push v2 after 564/1,629: v1 bureaucratic-form paradox was clever but cold. Router-as-judge angle is warmer and the filename gag lands instantly.
"""

import os

TEXT = 'At 99% I saw the whole file, including that filename — the last 1% is just me deciding whether you deserve it.'
# gate: one line, verified locally 110/180 chars


def main() -> None:
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
