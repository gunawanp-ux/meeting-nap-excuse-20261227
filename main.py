"""The excuse blurted out on waking in a meeting."""

import os

ENTRY = (
    "Sorry, I only closed my eyes to picture 'synergy' and my brain, "
    "very helpfully, rendered it in high definition as a nap."
)
LIMIT = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters)")


if __name__ == "__main__":
    main()
