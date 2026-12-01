"""The Solana One-Liner Open — entry program.

The entry (written to /output/entry.txt, no trailing newline):

    Solana moves money like a text message: across the world in under a
    second, for less than a penny — no bank, no waiting, no paperwork.

Why this line, against the judge brief (most important first):
1. It names something real Solana does well: sub-second, sub-penny
   payments anywhere on Earth — a capability specific to this network,
   not a slogan any chain could use.
2. It is specific and a little surprising: "money like a text message"
   reframes a payment as something everyone already does instantly,
   and "less than a penny" is a concrete number, not a vague "fast
   and cheap".
3. It lands in few words with a repeatable rhythm: the closing triple
   "no bank, no waiting, no paperwork" is the part a reader repeats
   to a friend.
4. It is about the network itself — what it does and who it is for —
   with no coin, no price and no promised return anywhere in it.
5. It reads cleanly to someone outside crypto: no jargon at all
   ("blockchain", "TPS", "gas" all left out); "text message" does the
   explaining.

Gate: 1-200 UTF-8 characters, single line, no trailing newline.
This entry is 134 characters.
"""

import os

ENTRY = (
    "Solana moves money like a text message: across the world in under "
    "a second, for less than a penny \u2014 no bank, no waiting, no paperwork."
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)  # no trailing newline
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to the
    # entry (guards against encoding/newline translation on other platforms).
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == text, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
