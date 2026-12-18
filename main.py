"""The Funniest Excuse for Missing a Meeting: write the excuse.

The grader runs this program and judges the single line it writes
to /output/entry.txt (UTF-8, 1 to 150 characters; one English
sentence of at most 20 words) against the other entries two at
a time.
"""

import os

LINE = (
    "Sorry, I remembered the meeting at 3 a.m. and honestly "
    "thought the guilt counted as attendance."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run without a writable /output: show the line instead.
        print(LINE)


if __name__ == "__main__":
    main()
