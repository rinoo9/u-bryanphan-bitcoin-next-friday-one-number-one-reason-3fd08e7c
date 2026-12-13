"""Bitcoin Next Friday: one exact number, one concrete reason.

The call leans on positioning rather than a chart pattern. After nine
down weeks the short side is crowded under a round number, and thin
holiday liquidity means a single push through that level can force
covering that carries price further than spot buying alone would.
"""

import os

ENTRY = (
    "$49,850 next Friday: shorts are crowded under $48,000 after "
    "nine down weeks, so thin holiday liquidity turns a push "
    "through resistance into forced covering."
)


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main() -> None:
    assert len(ENTRY) <= 160, "entry exceeds the 160 character limit"
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
