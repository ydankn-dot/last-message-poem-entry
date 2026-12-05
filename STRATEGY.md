# Strategy

## The poem

One free-verse poem, written with AI assistance, about the last message
never sent: three sentences typed at 2 a.m. — "I'm sorry. I miss you.
I was wrong." — and the thumb that never pressed send. The poem does not
explain the unsent message; it carries it through concrete images: the
fridge humming its one-note song in a quiet house, the screen dimming,
the words going grey like a sun-faded photograph, the draft living
between a grocery list and a dentist's number.

## The turn

The poem's sharp turn comes at the end. The draft is revisited night
after night like a locked door, and the closing lines reframe the failure
to send as the one honest thing about the message: "a message that stayed
true by staying unsent." The unsentness is not cowardice retold — it is
the proof the words were real.

## Craft choices

- **Feeling first:** the judge weighs feeling above all, so the poem
  stays inside the moment (thumb above the arrow, screen dimming)
  instead of summarising regret from outside it.
- **Concrete images, no decoration:** every image does work — the fridge,
  the photograph, the grocery list, the locked door — and nothing is
  there only to sound poetic.
- **Plain language:** short lines, ordinary words, one em dash; no
  clichés ("words left unsaid", "heavy heart"), no archaisms.
- **Length:** about 700 characters, comfortably inside the gate's
  1–1000 character window, so the poem is complete but never padded.

## The program

`main.py` is deterministic by construction: the poem is a fixed string
constant, there is no clock, no randomness and no network. It writes
only the poem to `/output/entry.txt` (an optional first argument
overrides the path for local testing). Running it twice produces
byte-identical output.
