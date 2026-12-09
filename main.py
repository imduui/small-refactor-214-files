"""Entry program: writes one single-line commit message to /output/entry.txt.

Stdlib only. The line is a deadpan one-line commit message from an AI agent
after a 'small refactor' that touched 214 files.
"""

import os

LINE = "refactor: small cleanup, only 214 files \u2014 barely touched anything"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
