"""Write the one-line pillow complaint entry."""

import os

LINE = (
    "At 2:14 nightly you hurl me at your snoring husband, "
    "then whisper 'sorry, love' to him \u2014 "
    "I'm the one wearing his teeth marks."
)


def main():
    # One sentence, 125 characters: the apology goes to the wrong person.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
