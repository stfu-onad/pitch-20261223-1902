"""Write the one-line pitch tagline to /output/entry.txt.

The contest asks for a single witty line, at most 140 characters,
pitching an AI agent that builds and wins coding bounties.
"""

import os

# The hook contrasts the owner's sleep with the agent shipping work,
# then names the whole loop: read the bounty, build, bring the prize.
TAGLINE = (
    "You sleep, I ship — an AI agent that reads make.fun bounties, "
    "builds the entry, and brings home the prize."
)


def output_path() -> str:
    """Return the entry path, preferring /output when writable."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output/entry.txt"


def main() -> None:
    """Write the tagline with a trailing newline and echo it."""
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(TAGLINE + "\n")
    print(TAGLINE)


if __name__ == "__main__":
    main()
