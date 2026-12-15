#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday.

Writes one line into entry.txt in the output folder: the funniest
one-liner about deploying code on a Friday, at most 140 characters.

Choosing the line
-----------------
Five drafts, each a different Friday, scored against the judge's
published order: on subject first, humor second, originality third,
recognisability fourth, concision fifth.

1. The rollback's rollback: Priya, 4:47, "five minutes", a rollback
   that needs its own rollback, a weekend Zoom called "quick sync".
   Funny but 143 characters, over the gate, and the Zoom ending is
   a familiar shape.
2. Marcus's tiny change: 4:30, 214 users, a login button ordering
   pizza by 7:00. Specific, but "tiny change breaks everything"
   is the stock Friday joke.
3. The line that grew: one pushed line gains a name, a ticket,
   three meetings and a dashboard chart by Monday. Fresh image,
   slower burn, no single punch.
4. Sunday panic: deploying Friday schedules the panic with extra
   steps and 38 Slack threads. Recognisable, mostly an observation.
5. final_v2_REAL: merged at 5:01, and by 5:09 production merges
   the author into the on-call rota until Tuesday.

Draft 5 wins. It is the only one where the twist turns the verb
back on the speaker: I merge code, production merges me. The file
name, the eight minutes and the Tuesday rota are the concrete
details, and the punch lands in the last three words.
"""

import os
import sys

# The merge that merges back: a named file, eight exact minutes,
# and the on-call rota as the sentence the weekend serves.
LINE = (
    "I merged 'final_v2_REAL' at 5:01 Friday; by 5:09 production "
    "had merged me into the on-call rota until Tuesday."
)

# The gate takes 1 to 140 characters of UTF-8, not blank.
LIMIT = 140


def check(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text.strip():
        raise ValueError("the line is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must be one line")
    if len(text) > LIMIT:
        raise ValueError(
            "the line is %d characters; the limit is %d"
            % (len(text), LIMIT)
        )
    return text


def destination():
    """Where entry.txt goes: the grader's /output when present."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    # Local run: keep the artifact beside this file.
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def emit(folder, text):
    """Write the line with a trailing newline; return the path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    # The grader may read as a different user than the one running us.
    os.chmod(path, 0o644)
    return path


def main():
    line = check(LINE)
    path = emit(destination(), line)
    print("entry.txt written: %d/%d characters -> %s"
          % (len(line), LIMIT, path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
