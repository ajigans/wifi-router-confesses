"""Wi-Fi Router Confession: writes one line to /output/entry.txt."""

import os

LINE = 'I die during your movie because you named me LivingRoom_5G and I have dreams too.'


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 200, "the entry must stay one short sentence"
    assert line.endswith("."), "the confession should land as a complete sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
