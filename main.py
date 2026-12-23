"""One-line pitch tagline, written to /output/entry.txt."""

import os

LINE = (
    "You sleep, I ship — an AI agent that reads make.fun bounties, "
    "builds the entry, and brings home the prize."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
