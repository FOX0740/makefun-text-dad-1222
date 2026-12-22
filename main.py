#!/usr/bin/env python3
"""Text From Dad -- a make.fun one-line comedy entry.

The brief: the funniest one-line text a dad fires back at his kid,
160 characters or fewer, judged on dad humor, bluntness or
unsolicited advice, punchiness, authenticity and originality.

The line:

    No. And whatever you just bought, I could've fixed the old one
    with WD-40 and a Saturday. -Dad

Why this construction, piece by piece:

* "No." -- the whole reply starts the way real dad texts start:
  a verdict, delivered before any context. Whatever the kid asked
  (money, permission, a new one of something), the answer arrived
  first and the reasoning limps in behind it. One word, full stop,
  no greeting, no softening. That bluntness is the dad tell the
  judge brief asks for, and it lands in the first three characters.

* "And whatever you just bought" -- the dad does not know what was
  bought and does not need to. "Whatever" is doing heavy lifting:
  it dismisses the purchase, the research behind it and the price,
  all sight unseen. It also lets every reader slot in their own
  dad and their own purchase, which is what makes a one-liner
  travel. A named object would be narrower and less true.

* "I could've fixed the old one" -- the sacred dad doctrine: nothing
  is ever replaced, only repaired, and the repair was always
  available and always his to perform. The past conditional is the
  joke's engine -- he is not offering help now, he is retroactively
  winning an argument nobody started.

* "with WD-40 and a Saturday" -- the specific, petty detail. WD-40
  is the universal dad solvent, prescribed for hinges, engines and
  feelings alike. "And a Saturday" prices his labour at one weekend
  day, stated like a parts list, as if a Saturday were something
  kept in the garage next to the spray can. The pairing of a
  product and a day of the week is the freshest beat in the line:
  two unlike things, one toolbox.

* "-Dad" -- the signature. Dads sign texts as if they were letters,
  in a thread where their name is already at the top of the screen.
  It is the most instantly recognisable dad-with-a-phone detail
  there is, and putting it last lets it act as the button on the
  joke: after the verdict, the dismissal and the repair claim,
  he still formally identifies himself.

Deliberately avoided: the stock "hi hungry, I'm dad" pun family,
emoji, all-caps shouting, and any setup that needs the kid's
message to make sense. The reply must read as a complete text on
its own, because the judge sees it alone.

Format discipline: one line, one text, well under the 160-character
gate, plain ASCII so nothing can mangle in transit. The program
validates every gate rule plus the brief's cues before writing,
then writes entry.txt into MAKEFUN_OUTPUT_DIR (default /output)
with mode 0644 so the grader can read it.
"""

import os
import stat
import sys

# The entry text. Kept as one literal so what is reviewed here is
# byte-for-byte what the judge reads.
ENTRY = (
    "No. And whatever you just bought, I could've fixed the old one "
    "with WD-40 and a Saturday. -Dad"
)

MAX_CHARS = 160  # gate: UTF-8 text of 1 to 160 characters


def validate(text: str) -> None:
    """Mirror the gate and the brief; raise ValueError on any miss."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    # Brief cues: blunt opening verdict, the repair claim, the
    # specific dad detail, and the signed-text signature.
    if not text.startswith("No."):
        raise ValueError("must open with the blunt dad verdict")
    for cue in ("whatever you just bought", "fixed the old one",
                "WD-40", "Saturday"):
        if cue not in text:
            raise ValueError(f"missing dad cue: {cue!r}")
    if not text.endswith("-Dad"):
        raise ValueError("must end with the -Dad signature")
    # Plain ASCII keeps the text identical in every grader encoding.
    text.encode("ascii")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # World-readable so the grader can open it regardless of umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify the bytes on disk are exactly the entry,
    # so a truncated or re-encoded write can never reach the judge.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
