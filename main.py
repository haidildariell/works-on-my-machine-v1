"""Entry writer for the make.fun one-line excuse bounty."""

import os

LINE = "It works on my machine because port 3000 is still Tuesday's server — 214 tests passed against a ghost, and at 9:03 a.m. the CEO applauded it."


ENTRY_NAME = "entry.txt"


def candidate_paths():
    """Preferred grader path first, local fallback second."""
    return [
        os.path.join("/output", ENTRY_NAME),
        os.path.join(".", "output", ENTRY_NAME),
    ]


def write_entry(target, text):
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    for target in candidate_paths():
        try:
            write_entry(target, LINE)
        except OSError:
            continue
        print(target)
        return
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
