"""Writes a one-sentence restaurant review of the Moon to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "The Moon's strict spacesuit dress code gave its Earth-lit crater patio an "
    "austere glamour until a silent waiter left me sipping $190 of pureed "
    "Dover sole through my helmet valve—two stars, strictly a drinks spot."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
