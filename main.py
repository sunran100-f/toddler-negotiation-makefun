from pathlib import Path

ENTRY = "I'll sleep after one story, one song, and a formal apology from the broccoli."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
