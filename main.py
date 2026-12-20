"""Toddler's One-Line Negotiation entry.

Writes a single deterministic toddler negotiation line to entry.txt in
the output directory named by OUTPUT_DIR or MAKEFUN_OUTPUT_DIR
(default /output). Standard library only; no network access.

Revision note: after the blind tournament, the winning line was
tightened and re-judged against the runner-up. The closing beat
"Zero is a number too" became "Zero counts" -- shorter, more like a
toddler's flat insistence, and it carries a double meaning (zero is
a number, and the toddler's pick counts) that lands the joke harder
on a single read. Validation was also hardened to reject carriage
returns, not just newlines, so the output is truly one line.
"""

import os
import tempfile
from pathlib import Path

ENTRY = "You said pick a number of bites, Mama. I pick zero. Zero counts."


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        raw = (os.environ.get(name) or "").strip()
        if raw:
            return Path(raw)
    return Path("/output")


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(ENTRY.encode("utf-8"))
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
