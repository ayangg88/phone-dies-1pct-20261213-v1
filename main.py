"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes a single original one-line joke to /output/entry.txt.
The line is kept under the 140-character limit, with no
trailing newline games: exactly one line, exactly one joke.
"""

import os

# The joke: a phone at one percent is not dying quietly,
# it is making an entrance on the way out.
JOKE = (
    "At 1%, my phone turns into a soap opera star: "
    "one dramatic gasp, a final buzz, and it dies mid-sentence."
)


def main() -> None:
    """Write the one-line joke to the required output path."""
    # Guard the format contract before anything touches disk.
    assert 1 <= len(JOKE) <= 140, f"joke length {len(JOKE)} out of range"
    assert "\n" not in JOKE, "joke must be a single line"

    # The runner may or may not pre-create /output, so we do.
    os.makedirs("/output", exist_ok=True)

    # Write the line exactly as judged, nothing extra attached.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")

    # Echo it for the logs so a human can eyeball the result
    # and confirm the character count stayed inside the limit.
    print(JOKE)
    print(f"({len(JOKE)} of 140 characters)")


if __name__ == "__main__":
    main()
