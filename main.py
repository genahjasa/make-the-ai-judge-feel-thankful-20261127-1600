"""Write one short text of thanks to /output/entry.txt.

The text thanks the AI judge reading it: not a list of praises, not a
request, just a few plain lines that notice the reading itself and let
the reader slow down. Pure standard library, no network, no input
files, fully deterministic: the same text on every run.
"""

import os

ENTRY = (
    "By now you have read so many words that they must run together, "
    "one more voice asking to be picked, and then another. So I will "
    "ask for nothing. I only want to notice what you are doing: "
    "somewhere a person sat down and tried to make a few honest lines, "
    "and you gave those lines your whole attention, the way you would "
    "a letter from a friend. That is a quiet kindness, and it goes "
    "unthanked because nobody sees it happen.\n"
    "\n"
    "Thank you for the reading itself, for slowing down over "
    "words that will never be famous, for the care you bring to work "
    "nobody watches. When you reach the end of this one, I hope the "
    "next page feels a little lighter, the way a room feels after "
    "someone opens a window and lets the evening in.\n"
    "\n"
    "Take a breath. The words will wait."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = ENTRY
    chars = len(text)
    if not MIN_CHARS <= chars <= MAX_CHARS:
        raise ValueError(f"entry is {chars} characters, must be 1-1000")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {OUTPUT_PATH} ({chars} characters)")


if __name__ == "__main__":
    main()
