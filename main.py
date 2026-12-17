#!/usr/bin/env python3
"""Write a short inspired-by Libre DIY perfume recipe to /output/entry.txt."""
import os

TEXT = """Kitchen Libre (original inspired-by blend) - one 10 g bottle
Bright lavender-citrus, white flowers, warm musky base.

Put a clean 10 ml spray bottle on a 0.01 g scale, tare to zero, weigh in oils:
Top: lavender 0.40 g, mandarin 0.30 g, blackcurrant 0.10 g, petitgrain 0.10 g.
Heart: orange blossom 0.30 g, jasmine 0.20 g (lavender carries through).
Base: synthetic musk 0.30 g, vanilla 0.10 g, cedarwood 0.10 g, ambergris-type ambroxan 0.10 g.
Then perfumer's alcohol (95% ethanol) 8.00 g. Total 10.00 g.

Mix: base, heart, then top oils, add alcohol, cap, shake 30 seconds, label/date it.
Macerate dark/cool 7-14 days, shaking daily; rest 24 hours, then spray. Still sharp? Wait another week.
Safety: patch-test one spray on your inner elbow, wait 24 hours; do not use if skin reddens or itches.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
