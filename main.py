import os
import sys
from pathlib import Path


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    base = Path(__file__).parent
    source = base / "entry.txt"
    if not source.is_file():
        fail("entry.txt not found beside main.py")

    raw = source.read_text(encoding="utf-8")
    text = raw.strip()

    if not text:
        fail("entry is blank")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line with no internal newline")
    if any(ord(ch) < 32 for ch in text):
        fail("entry contains a control character")
    if not (1 <= len(text) <= 199):
        fail(
            f"entry is {len(text)} characters; the gate allows 1-199 "
            "characters, so shorten or lengthen entry.txt"
        )
    if text[-1] not in ".!?":
        fail("entry must end with sentence punctuation")
    if any(ch in text[:-1] for ch in ".!?"):
        fail("entry must be a single sentence")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
