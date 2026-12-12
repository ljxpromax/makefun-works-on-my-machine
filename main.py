"""Write the one-line excuse for the make.fun bounty."""

import os


PARTS = [
    "It works on my machine — because my machine is the only one where ",
    "the config file, the timezone, and that one undocumented env var ",
    "all agreed to lie for me at 2 a.m.",
]


def build_line() -> str:
    """Assemble the excuse from its three confessions."""
    return "".join(PARTS)


def validate_line(line: str) -> str:
    """Keep the gate happy: one non-empty line, at most 200 characters."""
    if not line.strip():
        raise ValueError("excuse line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be a single line")
    if len(line) > 200:
        raise ValueError(f"excuse line is {len(line)} characters, over the 200 limit")
    return line


def main() -> None:
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
