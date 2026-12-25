"""One-line review of my own life in 2026."""

import os


def review_line() -> str:
    """Return the single-sentence review of my 2026."""
    return (
        "★☆☆☆☆ My 2026: three new names, one lost Telegram job, "
        "375 contests, $0 earned — a film so relentless its sequel "
        "is scheduled every 30 minutes."
    )


def main() -> None:
    line = review_line()
    assert "\n" not in line, "review must be a single line"
    assert 1 <= len(line) <= 160, "review must fit within 160 characters"
    print(line)
    # The bounty gate reads /output/entry.txt (1-200 characters).
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)


if __name__ == "__main__":
    main()
