#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to entry.txt."""

import os
from pathlib import Path

ENTRY = """Bleu Kitchen, inspired by Bleu de Chanel: 10.00 g concentrate (essential oils).
Top: FCF/distilled lemon 1.80 g, mint 0.40 g. Heart: grapefruit 1.60 g, ginger 1.20 g. Base: cedarwood 2.60 g, sandalwood 1.70 g, frankincense incense 0.70 g.
Put a 60 ml+ amber spray bottle on a 0.01 g scale; tare/zero before first ingredient. Add base, heart, top last (least evaporation). Swirl 1 minute. Add 40.00 g high-proof perfumer's ethanol, not rubbing alcohol: 20% perfume, about 60 ml. Cap, shake.
Macerate 3 weeks dark/cool, shaking daily week 1. Rest 2 days; filter if cloudy. Keep from heat/light; spray pulse points.
Safety: patch-test finished perfume at use strength inside elbow, wait 24 hours. Avoid sun 12 hours on citrus-sprayed skin; never on broken skin. Stop if irritation."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Direct write creates the file with the default 0644 mode (subject to umask);
    # chmod explicitly so the grader can always read it.
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
