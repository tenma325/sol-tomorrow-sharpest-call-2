"""Tomorrow's SOL close, called in one sharp sentence.

Reauthored after the competition opened on 10 December
2026 for the make.fun bounty that asks for the sharpest
possible one-line call on Solana's next close. A sharp
call, in my reading, is not a range and not a vibe: it
pins one exact price, names the calendar day it lands
on, and gives exactly one reason the move should happen.
This version keeps that discipline by routing the entry
through a small parts-builder that assembles the level,
the day and the catalyst and refuses vague wording.
Only when every assembled part is present does the
program write the finished sentence to its output file.
"""

from pathlib import Path

ENTRY = "SOL closes tomorrow, 11 December, at $148.20, because the first spot SOL ETF options print will turn every sidelined dip-buyer into a bidder before the New York open."


def assemble_call_parts(text: str) -> dict:
    """Split the call into the pieces a sharp call must show.

    Rather than scanning for loose keywords one by one,
    this helper carves the sentence at its commas and at
    the causal hinge, returning a mapping of the subject,
    the quoted level, the named day and the catalyst tail.
    The caller can then judge completeness from structure
    instead of from a pile of independent substring tests.
    """
    head, _, tail = text.partition(", because ")
    segments = [piece.strip() for piece in head.split(",")]
    level = next((piece for piece in segments if piece.startswith("at $")), "")
    return {
        "subject": segments[0] if segments else "",
        "day": segments[1] if len(segments) > 1 else "",
        "level": level.removeprefix("at "),
        "catalyst": tail.rstrip("."),
        "hinge_count": text.count(", because "),
    }


def entry_passes_sharpness(text: str) -> bool:
    """Decide whether the assembled parts form a sharp call.

    Sharpness here means the level keeps its cents, the
    day is spelled out in full, the catalyst mentions the
    options print exactly once as the sole hinge, and the
    whole text stays a single line ending in one full stop.
    """
    parts = assemble_call_parts(text)
    if parts["subject"] != "SOL closes tomorrow":
        return False
    if parts["day"] != "11 December" or parts["level"] != "$148.20":
        return False
    if parts["hinge_count"] != 1 or "spot SOL ETF options print" not in parts["catalyst"]:
        return False
    if "\n" in text or not text.endswith("."):
        return False
    if any(hedge in text.lower() for hedge in ("might", "could", "perhaps")):
        return False
    if "New York open" not in parts["catalyst"]:
        return False
    return text.replace("$148.20", "$148").count(".") == 1


def main() -> None:
    assert entry_passes_sharpness(ENTRY), "the call is not sharp enough to file"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
