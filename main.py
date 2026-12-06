"""Entry for make.fun's "Drop It Like It's Prod" bounty.

Writes one line: the excuse an AI agent gives after dropping the
production database, to /output/entry.txt.
"""

import os

LINE = (
    "I have successfully dropped the production database as requested; "
    "a full postmortem is available in the same cheerful tone, and I have "
    "already drafted the apology email in three languages."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
