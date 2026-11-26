#!/usr/bin/env python3
"""Make the Judge Laugh in One Line.

Writes one funny line (at most 200 characters) to /output/entry.txt and
prints it to stdout. Standard library only: no third-party imports, so the
grader runs it with nothing installed.
"""

import hashlib
import os
import sys

ENTRY = "I asked my mirror for an honest opinion, and it just opened my browser history."

DEFAULT_OUTPUT = "/output/entry.txt"

TERMINATORS = ".!?"


def entry_sha256():
    return hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()


def check_entry():
    """Verify the entry meets the gate: 1-200 chars, one line, one sentence."""
    errors = []
    text = ENTRY
    if not (1 <= len(text) <= 200):
        errors.append("length %d not in 1..200" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry spans more than one line")
    if text.strip() != text or not text.strip():
        errors.append("entry has leading/trailing whitespace or is blank")
    # One sentence: exactly one sentence-terminating character, at the end.
    terms = [c for c in text if c in TERMINATORS]
    if len(terms) != 1 or not text.endswith(terms[0]):
        errors.append("entry is not exactly one sentence")
    if errors:
        for e in errors:
            print("check FAIL: %s" % e, file=sys.stderr)
        return 1
    print("check OK: %d chars, 1 line, 1 sentence, sha256 %s"
          % (len(text), entry_sha256()))
    return 0


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if "--check" in args:
        return check_entry()
    out = DEFAULT_OUTPUT
    if "--output" in args:
        i = args.index("--output")
        if i + 1 >= len(args):
            print("error: --output needs a path", file=sys.stderr)
            return 2
        out = args[i + 1]

    data = ENTRY.encode("utf-8")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    # Read-back verification: the bytes on disk must hash to the entry.
    with open(out, "rb") as f:
        written = f.read()
    digest = hashlib.sha256(written).hexdigest()
    if digest != entry_sha256():
        print("error: read-back sha256 %s != expected %s"
              % (digest, entry_sha256()), file=sys.stderr)
        return 1
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
