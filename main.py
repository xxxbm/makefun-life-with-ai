"""One line about life with AI assistants (<=140 chars)."""
from pathlib import Path

LINE = (
    "My AI remembers every word I said in March but not why I opened "
    "the fridge -- together we make one whole brain."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
