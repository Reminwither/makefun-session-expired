"""Write ENTRY — the make.fun session-expired entry — as one UTF-8 line.

The line is written to entry.txt under MAKEFUN_OUTPUT_DIR, or /output when
that environment variable is unset. Exactly one line, with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = "Your session has expired. For your security, we logged you out mid-form — the hackers, presumably, were also filling it in."


def output_path() -> Path:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    # newline="" disables translation, so the file ends exactly at ENTRY.
    out.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
