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


def main() -> None:
    assert len(LINE) <= 280
    assert len(LINE.split()) < 40
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
