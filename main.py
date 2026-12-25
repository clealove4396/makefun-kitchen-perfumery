#!/usr/bin/env python3
"""Bench Santal: a Santal 33-inspired DIY formula (not Le Labo's formula).

Writes one text of at most 1000 characters to /output/entry.txt.
The concentrate below is 20.00 g, diluted in 80.00 g perfumer's alcohol
for a 100 g eau de parfum at 20% concentration. Standard library only.
"""
import os

# Grams of concentrate, grouped the way a perfumer weighs them out.
TOP = [("cardamom oil", 0.60), ("violet leaf absolute (10% in DPG)", 0.40)]
HEART = [("methyl ionone", 2.40), ("Hedione", 2.40), ("orris butter", 0.10)]
BASE = [
    ("Javanol", 3.20),
    ("Polysantol", 2.60),
    ("sandalwood oil", 1.50),
    ("Iso E Super", 2.50),
    ("ambroxan", 1.80),
    ("Virginia cedarwood", 1.40),
    ("cypriol oil", 0.80),
    ("isobutyl quinoline (10% in DPG)", 0.30),
]
ALCOHOL_G = 80.00  # perfumer's alcohol, 96% ethanol

ENTRY = """Bench Santal (Santal 33-inspired, not Le Labo's formula): 100 g eau de parfum, 20% concentrate. Use a 0.01 g scale, bottle.
TOP: cardamom oil 0.60 g; violet leaf absolute (10% in DPG) 0.40 g.
HEART: methyl ionone 2.40 g; Hedione 2.40 g; orris butter 0.10 g.
BASE: Javanol 3.20 g; Polysantol 2.60 g; sandalwood oil 1.50 g; Iso E Super 2.50 g; ambroxan 1.80 g; Virginia cedarwood 1.40 g; cypriol oil 0.80 g; isobutyl quinoline (10% in DPG) 0.30 g.
Concentrate 20.00 g + perfumer's alcohol (96% ethanol) 80.00 g.
Weigh base, heart, then top into glass; stir, rest capped 48 h. Add alcohol, stir clear, bottle, label/date. Macerate sealed, cool, dark 4 weeks: shake daily week 1, then weekly. Chill 24 h, filter if cloudy, rest 1 week. Creamy sandalwood/iris over dry cedar, papyrus-like cypriol, whisper of leather.
Safety: never wear concentrate neat. Patch-test on inner forearm; wait 24-48 h, stop if burning/itching/redness. Avoid eyes, broken skin, flames; check IFRA limits before scaling."""


def check() -> None:
    concentrate = sum(g for _, g in TOP + HEART + BASE)
    assert abs(concentrate - 20.00) < 1e-9, concentrate
    assert abs(concentrate + ALCOHOL_G - 100.00) < 1e-9
    # Every weighed material and its grams must appear in the entry text.
    for name, grams in TOP + HEART + BASE:
        assert f"{name} {grams:.2f} g" in ENTRY, name
    # The brief asks for top/heart/base grams, a dilution ratio,
    # maceration steps and a patch-test note: fail loudly if any is lost.
    for required in ("TOP:", "HEART:", "BASE:", "20% concentrate",
                     "Macerate", "Patch-test", "IFRA"):
        assert required in ENTRY, required
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip() and ENTRY.strip()
    assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY


def main() -> None:
    check()
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
            print(f"Wrote {len(ENTRY)} chars to {path}")
            print(ENTRY)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
