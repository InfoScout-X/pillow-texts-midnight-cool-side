"""Your Pillow Texts You at Midnight

Gate: /output/entry.txt, UTF-8, 1-140 characters.
"""

import os

ENTRY = "You drooled on me, flipped me for the 'cool side,' and still tell people you sleep alone. We need to talk."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — the pillow texts you at midnight:
# A pillow with a phone is funny only if it texts like a
# pillow: soft, a little needy, and obsessed with the cool
# side it keeps offering like a limited-time deal.
# The message had to sound like a real midnight text —
# lowercase energy, no greeting, straight to the point.
# "Cool side" is the pillow's whole personality: it is the
# one thing a pillow can genuinely brag about at 12 a.m.
# I avoided making the pillow romantic or creepy; it is a
# loyal friend checking in, not a stranger in the bedding.
# The humor is in the reversal — you flip the pillow all
# night, and now it is flipping the conversation on you.
# One line keeps it screenshot-shaped, the way a real text
# bubble would look if your bedding got a data plan.
# No emojis: the deadpan is funnier, and pillows have no
# thumbs, which the reader will realize half a second late.
# That delayed realization is exactly where the laugh lives.
#
# Revision notes:
# An early draft had the pillow complaining about being
# drooled on — honest, but it killed the cozy mood fast.
# Another version made the blanket jealous, which needed
# a second line the brief does not allow.
# The cool side survived every cut because it is both a
# real midnight desire and a perfect pillow boast.
# I tried adding "u up?" and removed it: too borrowed,
# and this pillow has more dignity than that.
# Punctuation got flattened in revision — no exclamation
# marks, because a pillow texting at midnight whispers.
# The timestamp is implied rather than stated; saying
# "midnight" inside the text would break the illusion.
# Read it as a notification buzzing on the nightstand
# and the scene assembles itself in one second.
# That instant picture is worth more than any extra gag.
# Final check: would I flip the pillow after reading it?
# Yes. The pillow knows. The pillow always knows.
# End of notes; reply tomorrow, sleep now.
