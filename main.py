"""Write one honest line in the voice of a wallet after payday.

The line is a fixed, deterministic string of at most 200 characters,
naming the exact purchases and bill that emptied the wallet. It is
written to /output/entry.txt, the path the competition harness reads,
creating the directory first so the program does not depend on the
current working directory.
"""

from pathlib import Path

LINE = (
    "Yesterday I held a paycheck; today I'm a loyalty card, two coins, "
    "and receipts for $63 sneakers, a $19 Steam sale, and rent that "
    "left before the shoes fit."
)


def check(line: str) -> str:
    """Fail loudly rather than emit a line outside the competition gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line:
        raise ValueError("line must be one line")
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(check(LINE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
