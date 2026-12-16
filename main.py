#!/usr/bin/env python3
"""Write the winning bed's-excuse one-liner to the output file.

The competition gate requires /output/entry.txt to be UTF-8 text holding
a single line of 1-280 characters, not only white space. When
MAKEFUN_OUTPUT_DIR is set, the entry is written to entry.txt inside that
directory instead (used for local testing); otherwise it goes to
/output/entry.txt. The write is atomic (temp file in the same directory,
then os.replace) and the result is chmod 0644.

Standard library only. Deterministic: the same line is written every run.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = (
    "It's me, your bed: I've told Monday you died, the blanket's got "
    "you burrito-wrapped, and the pillow won't testify, so you're "
    "staying."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Raise ValueError unless text satisfies the entry gate.

    Beyond the gate itself (single line, 1-280 characters, not only
    white space), this rejects leading/trailing whitespace and any
    control characters, so the file on disk is exactly the line a
    judge should read.
    """
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for char in text:
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError(
                f"entry contains a control character: U+{ord(char):04X}"
            )


def output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)

    # Atomic write: temp file in the same directory, fsync, replace.
    fd, tmp_name = tempfile.mkstemp(
        dir=str(path.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp:
            tmp.write(ENTRY + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)

    # Read back and confirm what landed on disk matches the entry exactly
    # (ignoring the single trailing newline we wrote).
    written = path.read_text(encoding="utf-8")
    if written.rstrip("\n") != ENTRY:
        raise ValueError("read-back check failed: file content differs")
    validate(written.rstrip("\n"))

    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
