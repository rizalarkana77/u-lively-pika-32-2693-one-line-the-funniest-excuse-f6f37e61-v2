#!/usr/bin/env python3
"""A custody hearing where the parents are household electronics.

The alarm swears the GPS had morning duty. The GPS swears the alarm
did. While the two of them argue jurisdiction, their human sleeps
straight through the hearing and wakes up already late for work.
"""

import os
import sys

# The ruling, handed down in exactly one sentence.
RULING = (
    "I am late because my alarm and my GPS had a custody dispute "
    "over me this morning, and each one swore the other was "
    "responsible for waking me up."
)

LIMIT = 280
CLOSERS = ".!?"

# Exhibit notes, for anyone auditing why this excuse survives scrutiny:
# - the alarm was set, charged, and technically functional all night;
# - the GPS knew the route, the traffic, and the arrival estimate;
# - neither device lacked information, only a sense of responsibility;
# - the human, asleep, was the only party without legal counsel;
# - sunrise arrived as an uninvited witness and settled nothing;
# - the commute then happened at the speed of embarrassment.
# In short: the hardware worked perfectly and the organisation failed,
# which is exactly how most late arrivals actually happen in offices.
# A one-line excuse has no room for that whole story, so the sentence
# above compresses the hearing, the blame-shifting, and the verdict
# into a single breath that a manager can read before coffee cools.
# The validation below keeps that compression honest: one sentence,
# one line, no padding, and short enough to fit any form field.


def cross_examine(sentence):
    """Question the sentence hard; return it only if it holds up."""
    if sentence.strip() != sentence:
        raise ValueError("padding around the sentence")
    if any(ch in sentence for ch in "\r\n"):
        raise ValueError("the excuse must stay on one line")
    if not 1 <= len(sentence) <= LIMIT:
        raise ValueError(f"length {len(sentence)} outside 1..{LIMIT}")
    closers_found = [ch for ch in sentence if ch in CLOSERS]
    if len(closers_found) != 1 or sentence[-1] not in CLOSERS:
        raise ValueError("exactly one sentence, ending in . ! or ?")
    sentence.encode("utf-8")  # must survive as clean UTF-8
    return sentence


def clerk_office():
    """Where the ruling gets filed: sandbox first, local fallback."""
    for folder in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(folder, exist_ok=True)
            probe = os.path.join(folder, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(folder, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable folder for entry.txt")


def main():
    sentence = cross_examine(RULING)
    path = clerk_office()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(sentence)
    # Court adjourned: report what was filed, and where it lives.
    print(f"ruling filed: {len(sentence)} chars -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
