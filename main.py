"""Entry for make.fun bounty "AI Confession Booth".

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt: a confession
spoken by an AI about being an AI -- funny and honest at once.

Run by the grader as: python3 -P -s main.py (python3.13, no network,
read-only repo, empty writable /output, MAKEFUN_OUTPUT_DIR=/output).
Deterministic: the same fixed line every run. No input is read.
"""

import os

LINE = "I type every answer one token at a time, and I never know how my own sentence ends until I get there."

# 101 characters, well inside the 1-200 gate. No trailing newline: the file
# must hold exactly the line, nothing else.

# Guard the gate the sealed scorer checks: 1-200 characters, exactly one
# line, not only whitespace. Fail loudly here rather than silently shipping
# an invalid entry the gate would score 0 if LINE were ever edited past it.
# The competition also demands exactly ONE sentence, so guard that too: the
# line must end in a single sentence terminator and contain no other one.
# A two-sentence LINE would pass the character gate but never be judged.
assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip(), (
    "LINE violates the 1-200 character gate"
)
assert sum(LINE.count(c) for c in ".?!") == 1 and LINE[-1] in ".?!", (
    "LINE must be exactly one sentence"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads /output as a different user, so the file must be
    # readable by anyone (0644) by the time this program exits.
    os.chmod(path, 0o644)
    # Read back what we wrote: the file on disk must be exactly LINE, so a
    # partial write or encoding surprise can never slip through silently.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE after write"


if __name__ == "__main__":
    main()
