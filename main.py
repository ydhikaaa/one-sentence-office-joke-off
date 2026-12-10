"""One-Sentence Office Joke-Off entry: writes the joke to /output/entry.txt."""

import os

JOKE = (
    "Our 'quick sync' is six people watching someone share the wrong "
    "screen (their job applications), two pretending their cameras broke, "
    "and me minuting a meeting that could've been one emoji."
)


def main() -> None:
    assert 1 <= len(JOKE) < 200, len(JOKE)
    assert JOKE.endswith(".") and JOKE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
