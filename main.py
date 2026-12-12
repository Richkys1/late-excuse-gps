"""Write the one-line late excuse entry."""

from pathlib import Path

LINE = (
    "Sorry I'm late — my GPS said 'recalculating' so many times "
    "I assumed we were both lost and stopped to comfort it."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    return line


def main() -> None:
    line = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
