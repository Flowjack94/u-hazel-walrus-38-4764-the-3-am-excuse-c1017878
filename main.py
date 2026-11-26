"""The 3 AM Excuse — one-line entry for make.fun.

Builds the excuse from three named fragments, validates it against the
competition's 1-200 character gate, and publishes it to the grader's
output directory. Writes nothing outside MAKEFUN_OUTPUT_DIR.
"""

import os


SETUP = "Sorry I'm late"
MIDDLE = "the 3 a.m. version of me promised the fridge we'd talk"
PUNCHLINE = "ticket #4821 is still waiting for an apology."


def build_line():
    """Assemble the excuse: setup, em dash, middle, comma, punchline."""
    return SETUP + " \u2014 " + MIDDLE + ", and " + PUNCHLINE


def check_line(line):
    """Gate: 1-200 chars, no control characters, no invisible characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError("entry length %d outside 1-200 chars" % len(line))
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry contains control characters")
    if any(0x200B <= ord(ch) <= 0x200F for ch in line):
        raise ValueError("entry contains invisible characters")
    return line


def publish(line):
    """Write the entry bytes to MAKEFUN_OUTPUT_DIR/entry.txt only."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise IOError("round-trip check failed for entry.txt")
    return path


def main():
    line = check_line(build_line())
    publish(line)


if __name__ == "__main__":
    main()
