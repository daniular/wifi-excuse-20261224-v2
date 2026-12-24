"""A Wi-Fi router's one-line excuse for dropping a call.

Candidates considered:
- the microwave screaming on 2.4 GHz and refusing to compete
  with a burrito (fun, but the interference gag is well-worn)
- the printer waking up and taking the network hostage for ink
- the cat sitting on the router and thinking she's the access point
- a turf war with the baby monitor, which has seen things
- the smart bulbs voting the router out as network admin

The last one wins: a house full of bulbs staging a coup is the
surprise, and a deposed router reporting it deadpan is the voice.
"""

from pathlib import Path

# Tightened after the first run: the "blinking box" tag was a second
# joke tacked on. Opening with a denial and ending on the demotion
# lands one punchline, at the end, in fewer characters.
LINE = (
    "I didn't drop your call; I was deposed — the 47 smart bulbs "
    "held a vote and I'm no longer network admin."
)
OUTPUT = Path("/output/entry.txt")


def check(line: str) -> str:
    # One line only, and inside the 160-character gate with room
    # to spare for the trailing newline in the output file.
    assert "\n" not in line, "entry must be a single line"
    assert 0 < len(line) + 1 <= 160, "entry is empty or too long"
    return line


def main() -> None:
    check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
