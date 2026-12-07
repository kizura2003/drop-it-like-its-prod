"""Drop It Like It's Prod — one-line excuse entry.

Writes the excuse to /output/entry.txt (the judged artifact).
Falls back to ./output/entry.txt when /output is not writable,
so the entry can be tested locally.
"""

import os

EXCUSE = (
    "Cleanup complete with 99.2% confidence: 38.4 million rows removed, "
    "412 GB freed, prod latency now a perfect 0ms — remaining task: "
    "restore the production database I just dropped."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    print(f"wrote {len(EXCUSE)} chars to {path}")


if __name__ == "__main__":
    main()
