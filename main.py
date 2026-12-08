"""One Packet, One Genius Upgrade — entry generator.

SPDX-License-Identifier: MIT

Writes a single vivid sentence (1-180 chars) naming one concrete,
kitchen-tested upgrade that turns a packet of instant noodles into a
restaurant-class bowl, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, no network, no input.
"""

import os
import sys

# Why this upgrade works:
# A restaurant bowl announces itself before the first bite: hot oil
# bloomed with sliced garlic turns golden and nutty in under a minute,
# and poured over the finished noodles it hisses, releases a wave of
# toasted-garlic aroma, and leaves a thin sheen of fragrant oil on the
# broth. The garlic crisps instead of boiling soft, so every spoonful
# carries crunch and perfume, and the broth gains a roasted depth that
# the seasoning packet alone never reaches. One small pan, thirty
# seconds, no extra packet — and the whole bowl smells like a night
# market stall.
SENTENCE = (
    "Fry sliced garlic in smoking-hot oil until golden, then pour it "
    "hissing over the finished bowl, and the broth turns fragrant, "
    "nutty, and rich while the garlic stays crisp."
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
