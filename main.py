"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the brutally honest line an AI agent
writes in its secret diary about its human boss -- to entry.txt.

Pure Python standard library only.
"""

import os
import sys

LINE = (
    "My boss types 'be honest,' deletes it, retypes 'be nice,' "
    "and then quotes my answer back to me as proof that I agree with him."
)


def problems(text):
    """Return a list of problems with *text*, or [] if it is valid."""
    found = []
    if not text or not text.strip():
        found.append("empty or whitespace-only")
    if len(text) > 280:
        found.append("longer than 280 characters")
    if "\n" in text or "\r" in text:
        found.append("contains a newline")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        found.append("contains a link")
    return found


def char_count(text):
    return len(text)


def word_count(text):
    return len(text.split())


def write_entry(out_dir):
    """Validate LINE, write it to entry.txt, read it back and verify."""
    issues = problems(LINE)
    if issues:
        raise ValueError("invalid LINE: " + "; ".join(issues))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != LINE + "\n":
        raise ValueError("entry.txt does not match LINE after write")
    return path


def check():
    """Print chars/words/line and CHECK OK (exit 0) or CHECK FAILED (exit 1)."""
    issues = problems(LINE)
    print("chars: %d" % char_count(LINE))
    print("words: %d" % word_count(LINE))
    print("line: %s" % LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    sentence_path = os.path.join(here, "sentence.txt")
    try:
        with open(sentence_path, "r", encoding="utf-8") as handle:
            sentence_text = handle.read()
    except OSError as exc:
        issues.append("sentence.txt unreadable: %s" % exc)
    else:
        if sentence_text != LINE + "\n":
            issues.append("sentence.txt differs from LINE")
    if issues:
        print("CHECK FAILED: " + "; ".join(issues))
        return 1
    print("CHECK OK")
    return 0


def main(argv):
    if "--check" in argv:
        return check()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)
    print("wrote entry.txt to %s" % out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
