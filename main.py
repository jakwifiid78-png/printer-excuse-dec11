"""Emit the one-line printer excuse entry for the make.fun contest."""

from pathlib import Path

ENTRY = (
    "It printed memes all morning, but the moment my deadline appeared, "
    "it entered witness protection and denied ever meeting my laptop."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
