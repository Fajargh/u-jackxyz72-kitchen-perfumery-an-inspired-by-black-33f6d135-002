#!/usr/bin/env python3
"""Write the Black Opium-inspired kitchen-perfumery entry to /output/entry.txt."""

import os

ENTRY = """Black Opium-inspired kitchen perfume (own blend from public notes, not the proprietary formula)

30g bottle, about 15% fragrance:
- 25.4g perfumer's alcohol (or 190-proof grain alcohol)
- 1.2g vanilla, 0.9g black coffee, 0.7g jasmine, 0.5g orange blossom
- 0.4g pear, 0.35g patchouli, 0.25g cedarwood, 0.2g pink pepper
Cosmetic-grade oils, weighed on a 0.01g scale.

1. In a clean glass bottle add patchouli, cedar and vanilla first, then coffee, jasmine and orange blossom, pear and pink pepper last.
2. Add the alcohol, cap, swirl gently 1 minute. Label with the date.
3. Macerate in a cool dark cupboard 2-4 weeks: shake daily week one, then leave it. Coffee and vanilla deepen; the peppery pear opening stays bright.
4. Rest 2 more days, decant into a spray bottle, leaving sediment behind.

Safety: patch-test a drop inside the elbow, wait 24 hours; stop if it itches or reddens. Never exceed each oil's supplier/IFRA limit. Flammable: keep from flame, eyes and children; do not ingest."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
