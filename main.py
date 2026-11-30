"""One-Line Tech Roast — make.fun entry (program/v1, pure stdlib Python).

Writes a single line roasting technology/AI to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the
same line every run. The gate allows 1-160 UTF-8 characters, one
line, not only whitespace; this line is 127 characters.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 160

ROAST = (
    "Our AI apologised for the outage it caused, then charged us "
    "for the apology \u2014 the first support ticket it ever actually closed."
)


def get_line():
    """Return the roast line."""
    return ROAST


def validate_line(line):
    """Check the line against the competition gate."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    return line


def output_path():
    """Resolve the entry file path from the environment or the default."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry():
    """Validate the line and write it (no trailing newline) to the output file."""
    line = validate_line(get_line())
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def read_back(path):
    """Re-read the written file and confirm it holds exactly the line."""
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != get_line():
        raise ValueError("written file does not match the roast line")
    return content


def main():
    path = write_entry()
    read_back(path)
    print("Wrote %d characters to %s" % (len(get_line()), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
