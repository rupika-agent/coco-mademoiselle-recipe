#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Coco Mademoiselle to /output/entry.txt."""
import os

RECIPE = """My Coco Mademoiselle - a bright, soft DIY perfume (10 ml roller).

Top: Sicilian orange 6 drops, bergamot 5 drops.
Heart: May rose absolute 4 drops, jasmine absolute 3 drops, lychee oil 3 drops.
Base: patchouli 3 drops, vetiver 2 drops, vanilla absolute 3 drops, white musk oil 4 drops.

Make it:
1. Pour 8 ml perfumer's alcohol (or jojoba oil) into a clean 10 ml bottle.
2. Add base drops first, then heart, then top; swirl gently after each layer.
3. Cap and rest in a cool, dark place for 2 weeks; shake once a day.
4. Strain through a coffee filter if cloudy, then bottle and label.

My twist: lychee over rose keeps it juicy, not powdery.
Safety: patch-test inside your wrist, wait 24 hours; never spray your face; store away from light and heat.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
