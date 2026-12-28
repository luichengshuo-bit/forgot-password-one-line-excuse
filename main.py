"""Write the one-line forgotten-password excuse to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "I changed it to something I’d remember after the breakup; apparently only the breakup stuck."


def main() -> None:
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
