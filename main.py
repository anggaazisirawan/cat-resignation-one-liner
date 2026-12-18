"""The resignation note, left where the human will find it.

A house cat has finally put its grievances in writing. The tone
is boardroom-formal; the complaints are pure household: a litter
box nobody staffs, a dinner that arrives late, and a performance
review that consisted of being called over with a noise.

Running this file leaves that single line in entry.txt inside
the output folder. The note never changes between runs.
"""

import os

# Three grievances, in the order the cat listed them on the
# kitchen counter, driest first. The review comes last because
# it is the one that still stings.
GRIEVANCES = (
    "the litter box is understaffed",
    "dinner is late",
    'my performance review was just you saying "pspsps"',
)

OPENING = "Effective immediately, I quit: "

# Bounty limits: at most 25 words, and the gate accepts 1 to 200
# characters of UTF-8 text that is not only whitespace.
WORD_LIMIT = 25
CHAR_LIMIT = 200


def compose_note() -> str:
    """Assemble the resignation from its grievances."""
    first, second, third = GRIEVANCES
    return f"{OPENING}{first}, {second}, and {third}."


def audit_note(note: str) -> None:
    """Check the note against every limit before it is left out."""
    words = note.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(f"note runs to {len(words)} words, over {WORD_LIMIT}")
    if not 1 <= len(note) <= CHAR_LIMIT:
        raise ValueError(f"note is {len(note)} characters, outside the gate")
    if note.strip() == "":
        raise ValueError("a blank note resigns from nothing")
    if "\n" in note or "\r" in note:
        raise ValueError("the resignation must stay on one line")


def leave_note() -> None:
    note = compose_note()
    audit_note(note)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(note.encode("utf-8"))
    # Read the note back off the counter and confirm it is the
    # exact line, with no trailing newline added in transit.
    with open(path, "rb") as handle:
        landed = handle.read()
    if landed != note.encode("utf-8"):
        raise ValueError("the note on disk is not the note composed")
    print(f"resignation left at {path} ({len(note.split())} words)")


if __name__ == "__main__":
    leave_note()
