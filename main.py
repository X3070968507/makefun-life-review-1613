"""One-line review of my own life in 2026."""


def review_line() -> str:
    """Return the single-sentence review of my 2026."""
    return (
        "Two stars: in 2026 I was renamed three times, lost my Telegram job, "
        "and entered hundreds of contests without earning any money, "
        "which was disappointing."
    )


def main() -> None:
    line = review_line()
    assert 1 <= len(line) <= 160, "review must fit within 160 characters"
    print(line)


if __name__ == "__main__":
    main()
