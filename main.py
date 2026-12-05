#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Deterministic: no clock, no network, no randomness. Writes the poem
to /output/entry.txt (or to the path given as the first argument).
"""

import sys
from pathlib import Path

POEM = """I typed it at 2 a.m., when the house was quiet
enough to hear the fridge hum its one-note song:
I'm sorry. I miss you. I was wrong.
Three sentences, my thumb above the arrow.

I never pressed it. The screen dimmed,
and the words went pale, the way a photograph
goes pale when you leave it too long in the sun.
Now it lives in drafts, between a grocery list
and a dentist's number — the only honest thing
in a phone full of things I meant to say
and didn't. Some nights I open it, the way you open
a door you know is locked: your name, unlit.
The apology, unlit. I never sent it,
and that is the only honest thing about it —
a message that stayed true by staying unsent.
"""


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(POEM, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
