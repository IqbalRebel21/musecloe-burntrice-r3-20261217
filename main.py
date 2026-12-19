"""Save the burnt rice: a three-step kitchen rescue (final revision).

DIAGNOSIS OF THE ROUND-2 FAILURE
--------------------------------
The sealed gate in the bounty detail is explicit: /output/entry.txt
must be UTF-8 text of 1 to 280 characters.  The previous entry was
written against an assumed 600-character cap and ran to roughly twice
the real limit, so it never reached the judge at all -- which is
exactly what a null score at rank 6204/6314 looks like: an entry the
gate refused ranks below every judged entry.  No wording improvement
could have saved it; the format itself was disqualifying.

This revision therefore treats 280 characters (including the final
newline) as a hard budget and spends every character on the judge's
criteria, in their published order:

1. Exactly three numbered steps, in English, rescuing the edible top
   layer -- unambiguous at a glance, so criterion 1 cannot be lost.
2. Practical right now with what is already at hand: stove, lid,
   spoon, wide bowl, a slice of bread and a towel.  No gadget, no
   shopping, no spare pot of rice, no rinsing under a tap.
3. Texture kept fluffy and separate: the rescued rice is spread
   thin and vented uncovered before any covering happens, the
   covered stage is only 3 minutes, and nothing wet touches the
   grains (no rinse, no added water, no vinegar steam).
4. Burnt smell cut and charred bits excluded by three separate
   mechanisms, because no single trick does both jobs:
   - stop and vent: off the heat at once, lid ajar, so smoky steam
     leaves instead of rising through the good rice; never stir,
     which would fold the scorched layer upward;
   - isolate: spoon only the pale top layer and stop a measured
     2 cm above the burn, discarding tan grains on sight and never
     scraping the bottom or sides, where char hides;
   - absorb the residue: after venting, a white-bread slice laid on
     the rice under a towel for 3 minutes takes up the last smoky
     vapour (the well-attested bread trick), then is removed before
     fluffing so no soggy crumb stays in the dish.
5. Short and clear: one action chain per step, exact cues a cook can
   check (1 min, 2 cm, 2 min, 3 min, pale vs tan), no wasted words.

Variants considered and rejected, with reasons:
- Bread/onion under a lid from the start, over the scorched pot:
  traps smoky steam over a still-hot base for 5-15 minutes; absorbs
  a little odour but steams the grains toward mush and removes no
  char.  Kept only as a short final stage, after separation.
- Onion half or lemon on top: mostly masks, flavours the whole dish
  whether wanted or not, same covered-steaming texture cost.
- Rinsing the rescued rice: washes off some smoke but leaves it
  cold, wet and starchy; reheating risks mush.  Fails texture.
- Cold-water quench of the pot base: genuinely stops residual
  scorching, but needs a sink, a metal pot, and characters the
  280 budget cannot spare once the buffer and bread cues are in;
  "off heat, lid ajar, 1 min" captures most of the benefit safely.
- Salt and butter rebalance: honest masking for faint bitterness,
  but it cannot remove smell or char, and the bread stage already
  covers the residue within the character budget.
- Diluting with fresh rice: mechanically sure, but spare cooked
  rice rarely exists at the moment of the accident.
"""

# Wording is trimmed to the gate with a few characters to spare:
# every surviving word either names an action, an exact cue (time,
# depth, colour), or a prohibition that keeps char out.  Articles
# were the first to go; no mechanism was.
STEPS = (
    "1. Off heat at once; don't stir. Lid ajar 1 min to vent smoky steam.",
    "2. Spoon pale top rice into wide bowl, stopping 2cm above burn; "
    "discard tan grains, never scrape.",
    "3. Spread 2cm thin, vent uncovered 2 min, fork once; lay white "
    "bread on top, towel-cover 3 min, remove, fluff.",
)

ENTRY = "\n".join(STEPS)

# --- Hard gate asserts: the exact failure that sank round 2. ---
assert len(STEPS) == 3, "exactly three steps"
assert [s[:2] for s in STEPS] == ["1.", "2.", "3."], "numbered in order"
assert 1 <= len(ENTRY) + 1 <= 280, (
    f"gate is 280 characters incl. newline, entry is {len(ENTRY) + 1}"
)
assert ENTRY.strip(), "not only white space"
assert ENTRY.isascii(), "plain ASCII, valid UTF-8 for any grader"

# Every mechanism the judge rewards must be present in the text.
for required in (
    "Off heat",        # stop making smoke
    "don't stir",      # do not fold char upward
    "Lid ajar 1 min",  # vent smoky steam, exact time
    "pale top rice",   # rescue only the edible layer
    "wide bowl",       # at-hand equipment, thin layer possible
    "2cm above",       # measured buffer over the burn
    "discard tan",     # visual discard rule for scorched grains
    "never scrape",    # char stays in the pot
    "vent uncovered 2 min",  # smoke escapes, texture protected
    "fork once",       # release trapped vapour without crushing
    "white bread",     # attested odour absorber for the residue
    "towel-cover 3 min",     # short covered stage, exact time
    "remove, fluff",   # absorber out, grains separated to serve
):
    assert required in ENTRY, f"missing mechanism: {required}"

# Rejected moves must stay out: each costs texture or practicality.
for rejected in ("rinse", "onion", "lemon", "vinegar", "stir the"):
    assert rejected not in ENTRY.lower(), f"rejected trick: {rejected}"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(f"Entry ({len(ENTRY)} chars, {len(ENTRY) + 1} with newline, "
          f"{len(STEPS)} steps, gate 280):\n")
    print(ENTRY)
    print("\nWrote /output/entry.txt")


if __name__ == "__main__":
    main()
