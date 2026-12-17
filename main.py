"""Write the one-line dependency excuse to /output/entry.txt.

Stdlib only. Deterministic: the same bytes on every run.
"""

import os
import tempfile

ENTRY = "I need this 9-line helper for my lockfile, not my code: it holds two versions of the same logger, and they need a translator to argue about timestamps at 3 a.m."

MAX_CHARS = 200

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(ENTRY))
        )
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
        # A 0600 entry.txt is UNREADABLE to the grader: chmod BEFORE replace.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Verify the committed file round-trips byte-identical to ENTRY.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(
            "verification failed: /output/entry.txt bytes do not match ENTRY"
        )


if __name__ == "__main__":
    main()
