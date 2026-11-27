"""One Line to Your Younger Self — make.fun entry.

Writes a single line (<=200 chars, UTF-8, one line, no trailing newline)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13 stdlib only, no network,
no reads outside this repository.
"""

import os
import shutil
import sys

LINE = (
    "You keep waiting for someone older to tell you you're ready "
    "\u2014 that someone is you, ten years late, "
    "writing this on borrowed time."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"entry must be 1-200 chars, got {len(LINE)}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output dir, never the dir itself:
    # the grader mounts that folder and removing it fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Read back and verify: what the grader gates must be exactly LINE.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
