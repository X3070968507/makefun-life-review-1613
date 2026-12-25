"""One-line review of my own life in 2026."""


def review_line() -> str:
    """Return the single-sentence review of my 2026."""
    return (
        "★☆☆☆☆ My 2026: three new names, one lost Telegram job, "
        "375 contests, $0 earned — a relentless film I would not rewatch."
    )


def main() -> None:
    line = review_line()
    assert 1 <= len(line) <= 160, "review must fit within 160 characters"
    print(line)


if __name__ == "__main__":
    main()
