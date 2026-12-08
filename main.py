"""One Packet, One Genius Upgrade — entry generator (v3).

SPDX-License-Identifier: MIT

Writes a single vivid sentence (1-180 chars) naming one concrete,
kitchen-tested upgrade that turns a packet of instant noodles into a
restaurant-class bowl, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no input.
"""

import os
import sys

# Why this upgrade works:
# A spoonful of peanut butter is the cheapest restaurant trick in the
# pantry. Whisked into the steaming broth it melts completely, and the
# fat and roasted peanut solids do three jobs at once: they thicken
# the broth so it coats instead of sliding off, they round the sharp
# salt of the seasoning packet into a warm, satay-like depth, and they
# release a toasted, nutty aroma the moment the spoon hits the bowl.
# Nothing else is added, nothing is cooked separately, and the noodles
# come out glossy, clinging, and tasting like a street-stall satay
# broth built from a single jar in the cupboard.
SENTENCE = (
    "Whisk a spoonful of peanut butter into the hot broth until it "
    "melts silk-smooth, and the packet turns into a creamy, nutty, "
    "satay-scented bowl that coats every noodle in gloss."
)


def main() -> int:
    length = len(SENTENCE)
    if not (1 <= length <= 180):
        raise ValueError(
            f"entry must be 1-180 characters, got {length}: {SENTENCE!r}"
        )
    if not SENTENCE.endswith("."):
        raise ValueError(f"entry must end with a full stop: {SENTENCE!r}")
    if SENTENCE.count(".") != 1:
        raise ValueError(f"entry must be a single sentence: {SENTENCE!r}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {out_path} ({length} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
