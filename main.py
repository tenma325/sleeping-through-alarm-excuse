"""An excuse from a sleeper who waited politely for ice cream.

Entry for the make.fun bounty 'Funniest Excuse for Sleeping
Through Your Alarm' (quiet-lynx-90-1758, December 2026
run). The brief wants one English line, between 1 and 140
characters, explaining how somebody slept straight through
the very sound that was meant to wake them up.

The excuse here blames a dream-side misidentification: the
alarm did ring, but inside the dream its jingle registered
as the neighbourhood ice-cream van. A well-mannered sleeper
does not chase an ice-cream van down the street; he lies
still and waits for it to come closer, which is precisely
how the whole morning slipped away unnoticed.
"""

from pathlib import Path

ENTRY = (
    "My alarm did go off, but I dreamed it was the ice-cream van, so I lay "
    "there politely waiting for it to drive closer."
)


def misidentification_intact(line: str) -> bool:
    """Check the van mix-up and the character window both hold.

    The joke needs three beats in order: the alarm genuinely
    rang, the dream relabelled it as the ice-cream van, and
    the sleeper waited politely instead of getting up. The
    checker also enforces the bounty's own window, at least
    one character and no more than one hundred and forty,
    on a single line with no breaks hiding inside it.
    """
    return (
        "alarm did go off" in line
        and "ice-cream van" in line
        and "politely waiting" in line
        and "\n" not in line
        and 1 <= len(line) <= 140
    )


def closing_motion() -> str:
    """Return the final hope that the van drives closer.

    The excuse ends on the van approaching, never arriving,
    which is why the sleeper is still in bed when the real
    morning starts. Pinning the last words keeps the ending
    open and dreamy instead of letting an edit resolve the
    scene with a wake-up the story never actually had.
    """
    return ENTRY[ENTRY.index("drive closer"):]


def polite_wait() -> str:
    """Return the phrase where good manners cause the damage.

    Waiting politely is the funniest decision in the line,
    because it turns oversleeping into etiquette. Keeping
    that exact phrase addressable means a future tidy-up
    cannot swap it for a blander verb and quietly flatten
    the whole excuse into a plain confession.
    """
    start = ENTRY.index("politely waiting")
    return ENTRY[start:start + len("politely waiting")]


def main() -> None:
    assert misidentification_intact(ENTRY), "the ice-cream van mix-up must hold"
    assert polite_wait() == "politely waiting"
    assert closing_motion() == "drive closer."
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
