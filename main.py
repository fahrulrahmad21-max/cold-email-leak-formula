"""A reusable cold-email subject-line formula with a filled example."""

FORMULA = (
    "Formula: [Name], your [specific leak] is costing [team] [number] "
    "\u2014 fix in [time]?"
)
EXAMPLE = (
    "Example: Maya, your checkout leak is costing support 40 tickets "
    "a week \u2014 fix in 10 minutes?"
)
LINE = f"{FORMULA} {EXAMPLE}"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280
MAX_WORDS = 39


def validate(line: str) -> None:
    """Keep the formula and example inside the competition gate."""
    assert 1 <= len(line) <= MAX_CHARS
    assert len(line.split()) <= MAX_WORDS
    assert "[Name]" in line and "Example:" in line


def main() -> None:
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
