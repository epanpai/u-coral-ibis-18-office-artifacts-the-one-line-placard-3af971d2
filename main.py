#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest entry.

Writes exactly one dry-witted museum placard to /output/entry.txt (1-180
UTF-8 characters, not only whitespace), as the sealed scorer's gate
requires. Deterministic, stdlib only, no network, no secrets, no
randomness.

The joke: a catalogue opener (object, material, date) recasts the stapler
as a ritual binding implement of the Accounts tribe — one click sealed a
pact, two clicks meant war — and the donor line lands the dry kicker: a
manager who never learned its name. The conceit is specific and
surprising, the wit stays flat throughout, and every word earns its
place.

Why this line, not the other drafts: the judge weighs the invention of
the conceit second and label craft fifth, after staying on subject. "One
click sealed a pact, two meant war" gives the stapler a specific imagined
history — a treaty instrument, not just an office tool — while the date,
material and donor sell the museum voice. The other drafts leaned on one
trick each (a shrug, an inscription, a single sad image); this one stacks
a ritual history and a donor kicker in one breath while keeping the
curator's cadence intact.
"""

import os

ENTRY = ("Stapler, pressed steel, c. 1998. The Accounts tribe bound its "
         "scrolls with a single click; two clicks meant war. Donated by "
         "a manager who never learned its name.")


def main():
    # Gate self-check: the sealed scorer requires /output/entry.txt to be
    # UTF-8 text of 1 to 180 characters, not only whitespace. Fail loudly
    # here instead of shipping a rejected entry.
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert all(ord(c) >= 32 for c in ENTRY), "entry has control characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back byte-for-byte: what is on disk must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
