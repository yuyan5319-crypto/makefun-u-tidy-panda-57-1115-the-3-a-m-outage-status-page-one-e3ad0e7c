"""Write the 3 A.M. outage status line to the output directory."""

import os
import re

LINE = (
    "It's 3am, production is down, and we're on it — please go back to "
    "sleep; the pager already did the panicking for all of us."
)


def check(line: str) -> None:
    """Enforce the gate: one line, 1-140 characters, one sentence.

    The sentence count only treats punctuation followed by whitespace
    or end-of-line as a sentence break, so abbreviations inside the
    line would not inflate the count.
    """
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, need 1-140")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    sentences = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentences) != 1:
        raise ValueError(f"line has {len(sentences)} sentences, need 1")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != LINE:
        raise ValueError("read-back does not match the status line")
    print(written)


if __name__ == "__main__":
    main()
