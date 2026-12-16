"""2 A.M. Bank Text: One Liner — entry program.

Writes the single bank-account text to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
"""

import os

ENTRY = (
    "2:12 a.m.: $174 jacket, $0.87 cashback. "
    "At this rate it pays for itself in 200 jackets. "
    "I ran the numbers so you don't have to."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 179, len(text)
    assert "\n" not in text
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(text)
            print(f"wrote {len(text)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
