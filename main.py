"""One Packet, One Genius Upgrade — entry generator.

Writes a single vivid sentence (1-180 chars) naming one concrete,
kitchen-tested upgrade that turns a packet of instant noodles into a
restaurant-class bowl, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no input.
"""

import os
import sys

# Why this upgrade works:
# An egg dropped into a hard boil turns rubbery and clouds the broth,
# but in the last minute the simmer is gentle enough that the residual
# heat sets the egg slowly. A steady swirl pulls it into thin silk
# ribbons instead of one clump, and those ribbons thicken the broth just
# enough to turn it glossy and coat every noodle — the noodles themselves
# only spend a minute in the pot after the egg goes in, so they stay
# springy instead of going soft. One egg, no extra pan, no extra cost.
SENTENCE = (
    "Crack an egg into the last minute of simmering and swirl it into silk, "
    "and the broth turns glossy, rich, and restaurant-smooth while the "
    "noodles stay springy."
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
