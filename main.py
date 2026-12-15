"""Entry for make.fun bounty: One Line: The Funniest Reason You Are Running Late Today.

Writes the one-line entry to /output/entry.txt (override the directory
with MAKEFUN_OUTPUT_DIR for local testing). No arguments, no tempfile.
"""

import os

ENTRY = "I'm late because my 8-year-old staged a full courtroom trial for the missing TV remote at 7:30, I was the prime suspect, and the judge (also 8) refused to grant me bail before breakfast."


def main():
    # Bounty gate: entry.txt must be 1-200 characters. Fail loudly rather
    # than write an entry the gate would reject.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
