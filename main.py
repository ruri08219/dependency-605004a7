"""Emit the dependency one-liner as the graded entry file."""

from pathlib import Path

LINE = (
    "I need this 9-line helper for my lockfile, not my code: "
    "it holds two versions of the same logger, and they need "
    "a translator to argue about timestamps at 3 a.m."
)

TARGET = Path("/output/entry.txt")
LIMIT = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry spans more than one line")
    text.encode("utf-8")  # the gate reads the file as UTF-8


def emit():
    validate(LINE)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    staging = TARGET.with_name(".entry-staging.txt")
    staging.write_text(LINE, encoding="utf-8", newline="\n")
    staging.chmod(0o644)
    staging.replace(TARGET)
    if TARGET.read_bytes() != LINE.encode("utf-8"):
        raise ValueError("written entry differs from the intended line")


if __name__ == "__main__":
    emit()
