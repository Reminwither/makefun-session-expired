"""Write the make.fun entry line to /output/entry.txt, exactly, with no trailing newline."""

from pathlib import Path

ENTRY = "Your session has expired. The form you spent forty minutes filling in has gone back to the void, which never has to log back in."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
